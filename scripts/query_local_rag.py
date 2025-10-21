"""Hybrid local RAG query that blends lexical TF-IDF with local embeddings and Gemma completions."""
from __future__ import annotations

import argparse
import json
import logging
import os
import sys
from datetime import datetime, timezone
import re
from pathlib import Path
from textwrap import indent
from typing import Any, Dict, List, Tuple

import google.generativeai as genai
import joblib
import numpy as np
import spacy
from dotenv import load_dotenv
from pydantic import BaseModel, Field, ValidationError
from sklearn.metrics.pairwise import cosine_similarity

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.local_models import encode_retrieval, encode_rerank

ROOT_DIR = Path(__file__).resolve().parents[1]
STORE_DIR = ROOT_DIR / "lightRAG_store" / "vector_store"
CHUNK_METADATA_PATH = STORE_DIR / "chunk_metadata.jsonl"
TFIDF_MODEL_PATH = STORE_DIR / "tfidf_vectorizer.joblib"
TFIDF_MATRIX_PATH = STORE_DIR / "tfidf_matrix.joblib"
EMBEDDING_MATRIX_PATH = STORE_DIR / "embeddings.npy"
EMBEDDING_NORMS_PATH = STORE_DIR / "embedding_norms.npy"

# Schema Definitions
class QuantitativeResult(BaseModel):
    measurement_type: str = Field(description="e.g., 'Elemental Analysis'")
    property_name: str = Field(description="e.g., 'Carbon', 'Nitrogen'")
    value: float
    unit: str = Field(description="e.g., 'wt%', 'MJ/kg'")
    source_citation: str | None = Field(default=None, description="e.g., 'Table 1'")

class ExperimentalCondition(BaseModel):
    process_name: str = Field(description="e.g., 'Hydrothermal Liquefaction'")
    parameter: str = Field(description="e.g., 'Temperature', 'Pressure'")
    value: str = Field(description="The value and unit, e.g., '350 °C'")

# Load SpaCy model
nlp = spacy.load("en_core_web_sm")

NUMERIC_UNIT_TERMS = {
    "wt%",
    "wt.%",
    "wt. %",
    "wt %",
    "weight percent",
    "weight%",
    "mass%",
    "mass %",
    "%wt",
    "percent by weight",
}
TABLE_KEY_PHRASES = {
    "elemental analysis",
    "elemental composition",
    "ultimate analysis",
    "ultimate composition",
    "proximate analysis",
    "heteroatom analysis",
}
ELEMENT_TERMS = {"oxygen", "nitrogen", "sulfur", "carbon", "hydrogen", "heteroatom", "heteroatoms"}
TABLE_REF_PATTERN = re.compile(r"\btable\s+([0-9]+[a-z]?)", re.IGNORECASE)
INLINE_DATA_IMAGE_PATTERN = re.compile(r"!\[[^\]]*\]\(data:image[^)]*\)", re.IGNORECASE | re.DOTALL)
BASE64_LINE_PATTERN = re.compile(r"^[A-Za-z0-9+/=]{80,}$")
TABLE_HEAD_BOOST = 0.25
TABLE_KEYWORD_UNIT_BOOST = 0.1
TABLE_KEYWORD_MAX_BOOST = 0.3
TABLE_COLUMN_KEYWORDS: Dict[str, set[str]] = {
    "oxygen": {"oxygen", "o%", "o (%)", "oxygen%", "oxygen (wt%)"},
    "nitrogen": {"nitrogen", "n%", "n (%)", "nitrogen%", "nitrogen (wt%)"},
    "sulfur": {"sulfur", "sulphur", "s%", "s (%)", "sulfur%", "sulfur (wt%)"},
    "hhv": {"hhv", "higher heating value", "higher heating values", "heat value"},
}


def clean_chunk_text(text: str) -> str:
    """Strip embedded base64 blobs and inline data URIs that bloat token counts."""
    cleaned = INLINE_DATA_IMAGE_PATTERN.sub("", text)
    lower = cleaned.lower()
    marker = "![image](data:image"
    while marker in lower:
        start = lower.index(marker)
        end = cleaned.find(")", start)
        if end == -1:
            cleaned = cleaned[:start]
            break
        cleaned = cleaned[:start] + cleaned[end + 1 :]
        lower = cleaned.lower()
    lines: List[str] = []
    for line in cleaned.splitlines():
        lowered = line.lower()
        if "![image](data:image" in lowered:
            continue
        if BASE64_LINE_PATTERN.match(line.strip()):
            continue
        lines.append(line)
    collapsed = "\n".join(lines)
    collapsed = re.sub(r"[A-Za-z0-9+/=]{120,}", "", collapsed)
    collapsed = re.sub(r"\n{3,}", "\n\n", collapsed)
    collapsed = re.sub(r"\s{2,}", " ", collapsed)
    return collapsed.strip() or collapsed


def sanitize_chunk(chunk: dict) -> dict:
    """Return a shallow copy of the chunk with cleaned text."""
    cleaned_text = clean_chunk_text(chunk.get("text", ""))
    if cleaned_text == chunk.get("text"):
        return chunk
    updated = dict(chunk)
    updated["text"] = cleaned_text
    return updated


def resolve_table_keyword_targets(query: str) -> set[str]:
    normalized_query = query.lower()
    token_matches = {token.strip() for token in re.findall(r"[a-zA-Z]+", normalized_query)}
    targets: set[str] = set()
    for base, variants in TABLE_COLUMN_KEYWORDS.items():
        if base in token_matches or any(variant in normalized_query for variant in variants):
            targets.update(variant.lower() for variant in variants)
    if not targets:
        for variants in TABLE_COLUMN_KEYWORDS.values():
            targets.update(variant.lower() for variant in variants)
    return targets


def extract_table_header_columns(text: str) -> List[str]:
    columns: List[str] = []
    candidate_lines = 0
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith("|---") or set(line.replace("|", "").strip()) <= {"-", ":"}:
            continue
        if line.count("|") >= 2:
            candidate_lines += 1
            cols = [col.strip().lower() for col in line.split("|") if col.strip() and set(col.strip()) != {"-"}]
            columns.extend(cols)
            if candidate_lines >= 4:
                break
    # deduplicate while preserving order
    seen: set[str] = set()
    unique_columns: List[str] = []
    for col in columns:
        if col not in seen:
            seen.add(col)
            unique_columns.append(col)
    return unique_columns


def load_chunks() -> List[dict]:
    with CHUNK_METADATA_PATH.open(encoding="utf-8") as handle:
        raw_chunks = [json.loads(line) for line in handle]
    return [sanitize_chunk(chunk) for chunk in raw_chunks]


def load_vector_store():
    vectorizer = joblib.load(TFIDF_MODEL_PATH)
    matrix = joblib.load(TFIDF_MATRIX_PATH)
    return vectorizer, matrix


def load_embeddings():
    if not EMBEDDING_MATRIX_PATH.exists():
        return None, None
    embeddings = np.load(EMBEDDING_MATRIX_PATH)
    norms = (
        np.load(EMBEDDING_NORMS_PATH)
        if EMBEDDING_NORMS_PATH.exists()
        else np.linalg.norm(embeddings, axis=1)
    )
    return embeddings.astype(np.float32), norms.astype(np.float32)


def normalize_scores(scores: np.ndarray) -> np.ndarray:
    if scores.size == 0:
        return scores
    max_val = scores.max()
    min_val = scores.min()
    if max_val - min_val < 1e-9:
        return np.zeros_like(scores)
    return (scores - min_val) / (max_val - min_val)


def numeric_signal_score(text: str) -> float:
    """Heuristic score that detects tabular elemental-analysis snippets."""
    lower = text.lower()
    score = 0.0

    if any(phrase in lower for phrase in TABLE_KEY_PHRASES):
        score += 0.06

    unit_hits = sum(1 for phrase in NUMERIC_UNIT_TERMS if phrase in lower)
    if unit_hits:
        score += min(0.05 + 0.01 * (unit_hits - 1), 0.08)

    element_hits = sum(1 for term in ELEMENT_TERMS if term in lower)
    if element_hits:
        score += min(0.015 * element_hits, 0.05)

    digit_count = sum(ch.isdigit() for ch in text)
    if digit_count >= 6:
        score += min(0.01 * ((digit_count - 5) // 3 + 1), 0.04)

    percent_count = text.count("%")
    if percent_count >= 2:
        score += min(0.01 * percent_count, 0.04)

    if text.count("|") >= 2:
        score += 0.05

    return float(min(score, 0.15))


def apply_numeric_boost(
    top_hits: List[Dict[str, float]],
    contexts: List[dict],
    query: str,
) -> Tuple[List[Dict[str, float]], List[dict]]:
    """Inject heuristic boosts so short numeric/table chunks remain in the pool."""
    rescored: List[Tuple[Dict[str, float], dict]] = []
    keyword_targets = resolve_table_keyword_targets(query)

    for hit, ctx in zip(top_hits, contexts):
        updated_hit = dict(hit)
        total_boost = 0.0

        numeric_boost = numeric_signal_score(ctx["text"]) * 2.0
        updated_hit["numeric_boost"] = numeric_boost
        total_boost += numeric_boost

        header_columns = extract_table_header_columns(ctx["text"])
        table_head_boost = 0.0
        if header_columns:
            table_head_boost = TABLE_HEAD_BOOST
            updated_hit["table_head_boost"] = table_head_boost
            total_boost += table_head_boost

        keyword_matches: List[str] = []
        if header_columns and keyword_targets:
            keyword_matches = sorted({col for col in header_columns if any(term in col for term in keyword_targets)})
        if keyword_matches:
            keyword_boost = min(TABLE_KEYWORD_UNIT_BOOST * len(keyword_matches), TABLE_KEYWORD_MAX_BOOST)
            if keyword_boost > 0:
                updated_hit["table_keyword_boost"] = keyword_boost
                updated_hit["table_keyword_hits"] = keyword_matches
                total_boost += keyword_boost

        if total_boost > 0:
            updated_hit["score"] = float(updated_hit["score"] + total_boost)
            updated_hit["table_total_boost"] = float(total_boost)
        rescored.append((updated_hit, ctx))

    rescored.sort(key=lambda item: item[0]["score"], reverse=True)
    return [item[0] for item in rescored], [item[1] for item in rescored]


def extract_structured_data_regex(text: str) -> List[QuantitativeResult]:
    """
    Extract quantitative data from text using comprehensive multi-pattern regex.
    Patterns organized by property and applied in order of specificity.
    """
    results = []
    
    # Carbon patterns
    carbon_patterns = [
        # Table cell: | C | ... | value | or | Carbon | ... | value |
        re.compile(r"\|\s*(?:C|Carbon)\s*\|[^|]*\|\s*(\d{1,3}\.\d+)\s*(?:\||±)", re.IGNORECASE),
        # Prose: "78.7% carbon" or "carbon content of 78.7%"
        re.compile(r"(\d{1,3}\.\d+)\s*(?:wt[.\s]?%|%)\s+carbon", re.IGNORECASE),
        re.compile(r"carbon\s+content\s+(?:of|was|is)?\s*(\d{1,3}\.\d+)\s*(?:wt[.\s]?%|%)", re.IGNORECASE),
        # C% or %C format
        re.compile(r"C\s*%\s*\|?\s*(\d{1,3}\.\d+)", re.IGNORECASE),
        re.compile(r"%\s*C\s*\|?\s*(\d{1,3}\.\d+)", re.IGNORECASE),
        # "Carbon, wt.% dry | value" or "Carbon (wt%)"
        re.compile(r"(?:Carbon|carbon)\s*(?:,|\()\s*wt[.\s]?%[^|]*\|?\s*(\d{1,3}\.\d+)", re.IGNORECASE),
        # "Carbon dry basis | wt. % | value"
        re.compile(r"(?:Carbon|carbon)\s+dry\s+basis\s*\|?\s*wt[.\s]?%\s*\|?\s*(\d{1,3}\.\d+)", re.IGNORECASE),
    ]
    
    # Nitrogen patterns
    nitrogen_patterns = [
        # Table cell
        re.compile(r"\|\s*(?:N|Nitrogen)\s*\|[^|]*\|\s*(\d+\.?\d*)\s*(?:\||±)", re.IGNORECASE),
        # Prose
        re.compile(r"(\d+\.?\d*)\s*(?:wt[.\s]?%|%)\s+(?:nitrogen|N(?:\s|,|\.|\)))", re.IGNORECASE),
        re.compile(r"nitrogen\s+content\s+(?:of|was|is)?\s*(\d+\.?\d*)\s*(?:wt[.\s]?%|%)", re.IGNORECASE),
        # N% or %N
        re.compile(r"N\s*%\s*\|?\s*(\d+\.?\d*)", re.IGNORECASE),
        re.compile(r"%\s*N\s*\|?\s*(\d+\.?\d*)", re.IGNORECASE),
        # With parentheses or comma
        re.compile(r"(?:Nitrogen|nitrogen)\s*(?:,|\()\s*wt[.\s]?%[^|]*\|?\s*(\d+\.?\d*)", re.IGNORECASE),
        # "nitrogen content" in prose
        re.compile(r"nitrogen\s+(?:content|level)s?\s+(?:of|at)?\s*(\d+\.?\d*)\s*wt", re.IGNORECASE),
    ]
    
    # Oxygen patterns
    oxygen_patterns = [
        # Table cell (careful to match only single "O" in table context)
        re.compile(r"\|\s*(?:O|Oxygen)\s*\|[^|]*\|\s*(\d+\.?\d*)\s*(?:\||±)", re.IGNORECASE),
        # Prose
        re.compile(r"(\d+\.?\d*)\s*(?:wt[.\s]?%|%)\s+(?:oxygen|O(?:\s|,|\.|\)))", re.IGNORECASE),
        re.compile(r"oxygen\s+content\s+(?:of|was|is)?\s*(\d+\.?\d*)\s*(?:wt[.\s]?%|%)", re.IGNORECASE),
        # O% or %O
        re.compile(r"O\s*%\s*\|?\s*(\d+\.?\d*)", re.IGNORECASE),
        re.compile(r"%\s*O\s*\|?\s*(\d+\.?\d*)", re.IGNORECASE),
        # With parentheses or comma
        re.compile(r"(?:Oxygen|oxygen)\s*(?:,|\()\s*wt[.\s]?%[^|]*\|?\s*(\d+\.?\d*)", re.IGNORECASE),
        # "Oxygen dry basis"
        re.compile(r"(?:Oxygen|oxygen)\s+dry\s+basis\s*\|?\s*wt[.\s]?%\s*\|?\s*(\d+\.?\d*)", re.IGNORECASE),
    ]
    
    # Sulfur patterns (including sulphur spelling)
    sulfur_patterns = [
        # Table cell
        re.compile(r"\|\s*(?:S|Sulfur|Sulphur)\s*\|[^|]*\|\s*(\d+\.?\d*)\s*(?:\||±)", re.IGNORECASE),
        # Prose
        re.compile(r"(\d+\.?\d*)\s*(?:wt[.\s]?%|%)\s+(?:sulfur|sulphur|S(?:\s|,|\.|\)))", re.IGNORECASE),
        re.compile(r"(?:sulfur|sulphur)\s+content\s+(?:of|was|is)?\s*(\d+\.?\d*)\s*(?:wt[.\s]?%|%)", re.IGNORECASE),
        # S% or %S
        re.compile(r"S\s*%\s*\|?\s*(\d+\.?\d*)", re.IGNORECASE),
        re.compile(r"%\s*S\s*\|?\s*(\d+\.?\d*)", re.IGNORECASE),
        # With parentheses or comma
        re.compile(r"(?:Sulfur|sulphur|sulfur)\s*(?:,|\()\s*wt[.\s]?%[^|]*\|?\s*(\d+\.?\d*)", re.IGNORECASE),
        # Special: sulfur in ppm -> convert to wt% (10000 ppm = 1 wt%)
        re.compile(r"(?:Sulfur|sulphur)\s+dry\s+basis\s*\|?\s*wppm\s*\|?\s*(\d+)", re.IGNORECASE),
    ]
    
    # HHV patterns
    hhv_patterns = [
        # Standard: "HHV (MJ/kg) | 38.37"
        re.compile(r"HHV\s*\([^)]*MJ[^)]*\)\s*\|?\s*(\d+\.?\d*)", re.IGNORECASE),
        # Without parentheses: "HHV, MJ/kg | 35.6" or "HHV: 35.6 MJ/kg"
        re.compile(r"HHV\s*[,:]?\s*(\d+\.?\d*)\s*(?:MJ|±)", re.IGNORECASE),
        # Prose: "HHV of 44.9 MJ/kg", "energy density of 45.3 MJ kg -1"
        re.compile(r"(?:HHV|higher heating value|heating value|energy content|energy density)\s+(?:of|is|was|=)?\s*(\d+\.?\d*)\s*MJ", re.IGNORECASE),
        # Table header: HHV (MJ kg - 1 ) with value in next section
        re.compile(r"HHV.*?(\d+\.?\d+)\s*(?:\||$)", re.IGNORECASE),
    ]
    
    # Property configurations
    property_configs = {
        "Carbon": {
            "unit": "wt%",
            "measurement_type": "Elemental Analysis",
            "patterns": carbon_patterns,
            "valid_range": (0, 100),
        },
        "Nitrogen": {
            "unit": "wt%",
            "measurement_type": "Elemental Analysis",
            "patterns": nitrogen_patterns,
            "valid_range": (0, 100),
        },
        "Oxygen": {
            "unit": "wt%",
            "measurement_type": "Elemental Analysis",
            "patterns": oxygen_patterns,
            "valid_range": (0, 100),
        },
        "Sulfur": {
            "unit": "wt%",
            "measurement_type": "Elemental Analysis",
            "patterns": sulfur_patterns,
            "valid_range": (0, 100),
        },
        "HHV": {
            "unit": "MJ/kg",
            "measurement_type": "Energy Content",
            "patterns": hhv_patterns,
            "valid_range": (10, 50),
        },
    }
    
    # Extract data for each property
    for prop_name, config in property_configs.items():
        for pattern in config["patterns"]:
            matches = pattern.findall(text)
            for match in matches:
                # Handle both single group and multi-group matches
                value_str = match if isinstance(match, str) else match[0] if isinstance(match, tuple) else str(match)
                try:
                    value = float(value_str)
                    
                    # Validation: skip unreasonable values
                    min_val, max_val = config["valid_range"]
                    if not (min_val <= value <= max_val):
                        continue
                    
                    # Check for duplicates (same property and similar value)
                    if not any(
                        r.property_name == prop_name and abs(r.value - value) < 0.01
                        for r in results
                    ):
                        results.append(
                            QuantitativeResult(
                                measurement_type=config["measurement_type"],
                                property_name=prop_name,
                                value=value,
                                unit=config["unit"],
                            )
                        )
                except (ValueError, ValidationError):
                    continue
    
    return results


def apply_schema_boost(
    top_hits: List[Dict[str, float]],
    contexts: List[dict],
) -> Tuple[List[Dict[str, float]], List[dict]]:
    """Apply a score boost to chunks containing valid structured data."""
    
    # Use improved regex-based extraction for each chunk
    for i, ctx in enumerate(contexts):
        quantitative_results = extract_structured_data_regex(ctx["text"])
        
        if quantitative_results:
            schema_boost = 0.25
            top_hits[i]["schema_boost"] = top_hits[i].get("schema_boost", 0.0) + schema_boost
            top_hits[i]["quantitative_results"] = [r.model_dump() for r in quantitative_results]
            top_hits[i]["score"] = top_hits[i].get("score", 0.0) + schema_boost

    # Re-sort based on the new score with schema boost
    sorted_indices = sorted(range(len(top_hits)), key=lambda k: top_hits[k].get("score", 0.0), reverse=True)
    sorted_hits = [top_hits[i] for i in sorted_indices]
    sorted_contexts = [contexts[i] for i in sorted_indices]

    return sorted_hits, sorted_contexts


def is_table_like(text: str) -> bool:
    """Detect whether a chunk looks like a Markdown table or embedded numeric grid."""
    lower = text.lower()
    if text.count("|") >= 3:
        return True
    if any(unit in lower for unit in NUMERIC_UNIT_TERMS):
        return True
    if any(phrase in lower for phrase in TABLE_KEY_PHRASES) and (text.count("%") >= 2 or sum(ch.isdigit() for ch in text) >= 6):
        return True
    return False


def find_table_chunk_by_label(
    chunks: List[dict],
    doc_indices: List[int],
    label: str,
) -> int | None:
    label_norm = label.lower().strip().rstrip(").:,;]")
    if not label_norm:
        return None
    targets = {
        f"table {label_norm}",
        f"table-{label_norm}",
        f"table{label_norm}",
    }
    for idx in doc_indices:
        lower = chunks[idx]["text"].lower()
        if any(target in lower for target in targets) and is_table_like(chunks[idx]["text"]):
            return idx
    return None


def find_nearby_table_chunk(
    chunks: List[dict],
    doc_indices: List[int],
    position: int,
    current_index: int,
    labels: List[str],
    *,
    max_offset: int = 6,
) -> int | None:
    normalized_labels = [label.lower().strip() for label in labels if label.strip()]
    for label in normalized_labels:
        candidate = find_table_chunk_by_label(chunks, doc_indices, label)
        if candidate is not None and candidate != current_index:
            return candidate

    for offset in range(1, max_offset + 1):
        for candidate_pos in (position - offset, position + offset):
            if 0 <= candidate_pos < len(doc_indices):
                candidate_idx = doc_indices[candidate_pos]
                if candidate_idx == current_index:
                    continue
                if is_table_like(chunks[candidate_idx]["text"]):
                    return candidate_idx

    for idx in doc_indices:
        if idx == current_index:
            continue
        if is_table_like(chunks[idx]["text"]):
            return idx

    return None


def expand_with_table_siblings(
    hits: List[dict],
    contexts: List[dict],
    chunks: List[dict],
    doc_index_map: Dict[str, List[int]],
    chunk_position_map: Dict[int, int],
    *,
    max_total_additions: int = 8,
    parent_bonus_weight: float = 0.1,
    query: str,
) -> Tuple[List[dict], List[dict]]:
    """Attach the highest-priority table siblings and boost their parent chunks."""
    if not hits or not contexts:
        return hits, contexts

    seen_indices = {hit["index"] for hit in hits}
    parent_sequence: List[Tuple[dict, dict]] = []
    candidate_pool: List[Dict[str, Any]] = []
    keyword_targets = resolve_table_keyword_targets(query)

    for base_hit, base_ctx in zip(hits, contexts):
        parent_sequence.append((base_hit, base_ctx))

        if "table" not in base_ctx["text"].lower():
            continue

        doc_id = base_ctx["doc_id"]
        doc_indices = doc_index_map.get(doc_id)
        if not doc_indices:
            continue

        base_index = base_hit["index"]
        position = chunk_position_map.get(base_index)
        if position is None:
            continue

        labels = TABLE_REF_PATTERN.findall(base_ctx["text"])
        candidate_idx = find_nearby_table_chunk(
            chunks,
            doc_indices,
            position,
            base_index,
            labels,
        )
        if candidate_idx is None or candidate_idx in seen_indices:
            continue

        candidate_chunk = chunks[candidate_idx]
        candidate_numeric_boost = numeric_signal_score(candidate_chunk["text"]) * 2.0
        candidate_header_cols = extract_table_header_columns(candidate_chunk["text"])
        candidate_head_boost = TABLE_HEAD_BOOST if candidate_header_cols else 0.0
        candidate_keyword_hits: List[str] = []
        candidate_keyword_boost = 0.0
        if candidate_header_cols and keyword_targets:
            candidate_keyword_hits = sorted({col for col in candidate_header_cols if any(term in col for term in keyword_targets)})
            if candidate_keyword_hits:
                candidate_keyword_boost = min(TABLE_KEYWORD_UNIT_BOOST * len(candidate_keyword_hits), TABLE_KEYWORD_MAX_BOOST)
        candidate_total_boost = candidate_numeric_boost + candidate_head_boost + candidate_keyword_boost
        priority = base_hit.get("score", 0.0) + candidate_total_boost + 0.05
        candidate_pool.append(
            {
                "parent_key": base_hit["index"],
                "parent_hit": base_hit,
                "parent_ctx": base_ctx,
                "candidate_idx": candidate_idx,
                "candidate_chunk": candidate_chunk,
                "candidate_numeric_boost": candidate_numeric_boost,
                "candidate_head_boost": candidate_head_boost,
                "candidate_keyword_boost": candidate_keyword_boost,
                "candidate_keyword_hits": candidate_keyword_hits,
                "candidate_total_boost": candidate_total_boost,
                "priority": priority,
            }
        )

    if not candidate_pool:
        return hits, contexts

    candidate_pool.sort(key=lambda item: item["priority"], reverse=True)
    selected_by_parent: Dict[int, List[Tuple[dict, dict]]] = {}
    parent_bonus: Dict[int, float] = {}
    additions = 0
    selected_candidate_indices: set[int] = set()

    def register_sibling(entry: Dict[str, Any]) -> None:
        parent_key = entry["parent_key"]
        candidate_chunk = entry["candidate_chunk"]
        parent_hit = entry["parent_hit"]
        parent_lex = float(parent_hit.get("lexical_score", 0.0))
        parent_sem = float(parent_hit.get("semantic_score", 0.0))
        parent_lex_norm = float(parent_hit.get("lexical_norm", 0.0))
        parent_sem_norm = float(parent_hit.get("semantic_norm", 0.0))
        sibling_score = float(parent_hit.get("score", 0.0) + entry["candidate_total_boost"])
        candidate_hit: Dict[str, Any] = {
            "index": entry["candidate_idx"],
            "score": sibling_score,
            "lexical_score": parent_lex,
            "semantic_score": parent_sem,
            "lexical_norm": parent_lex_norm,
            "semantic_norm": parent_sem_norm,
            "table_sibling": True,
            "table_source_chunk": entry["parent_ctx"]["chunk_id"],
            "sibling_priority": float(entry["priority"]),
        }
        if entry["candidate_numeric_boost"] > 0:
            candidate_hit["numeric_boost"] = float(entry["candidate_numeric_boost"])
        if entry["candidate_head_boost"] > 0:
            candidate_hit["table_head_boost"] = float(entry["candidate_head_boost"])
        if entry["candidate_keyword_boost"] > 0:
            candidate_hit["table_keyword_boost"] = float(entry["candidate_keyword_boost"])
            if entry["candidate_keyword_hits"]:
                candidate_hit["table_keyword_hits"] = entry["candidate_keyword_hits"]
        if entry["candidate_total_boost"] > 0:
            candidate_hit["table_total_boost"] = float(entry["candidate_total_boost"])
        if len(candidate_chunk["text"].split()) < 30:
            candidate_hit["retained_short"] = True

        selected_by_parent.setdefault(parent_key, []).append((candidate_hit, candidate_chunk))
        parent_bonus[parent_key] = parent_bonus.get(parent_key, 0.0) + entry["candidate_total_boost"]
        seen_indices.add(entry["candidate_idx"])
        selected_candidate_indices.add(entry["candidate_idx"])

    for entry in candidate_pool:
        if entry["candidate_idx"] in seen_indices:
            continue

        register_sibling(entry)
        additions += 1

        if additions >= max_total_additions:
            break

    fallback_additions = 0
    fallback_limit = len(candidate_pool)
    if fallback_limit > 0:
        for entry in candidate_pool:
            if entry["candidate_idx"] in selected_candidate_indices:
                continue
            if entry["parent_key"] in selected_by_parent:
                continue
            if fallback_additions >= fallback_limit:
                break
            if entry["candidate_idx"] in seen_indices:
                continue
            register_sibling(entry)
            fallback_additions += 1

    if not selected_by_parent:
        return hits, contexts

    final_hits: List[dict] = []
    final_contexts: List[dict] = []

    for base_hit, base_ctx in parent_sequence:
        parent_key = base_hit["index"]
        bonus = parent_bonus.get(parent_key, 0.0)
        if bonus > 0:
            base_hit["score"] = float(base_hit["score"] + bonus * parent_bonus_weight)
            base_hit["table_bonus"] = float(base_hit.get("table_bonus", 0.0) + bonus * parent_bonus_weight)

        final_hits.append(base_hit)
        final_contexts.append(base_ctx)

        for sibling_hit, sibling_ctx in selected_by_parent.get(parent_key, []):
            final_hits.append(sibling_hit)
            final_contexts.append(sibling_ctx)

    return final_hits, final_contexts


def hybrid_top_k(
    query: str,
    vectorizer,
    matrix,
    embeddings,
    embedding_norms,
    k: int,
    semantic_weight: float = 0.5,
) -> Tuple[List[Dict[str, float]], np.ndarray | None]:
    query_vec = vectorizer.transform([query])
    lexical_scores = cosine_similarity(matrix, query_vec).ravel()

    semantic_scores = np.zeros_like(lexical_scores)
    query_embedding = None
    if embeddings is not None and embedding_norms is not None:
        query_embedding = encode_retrieval([query])[0]
        query_norm = np.linalg.norm(query_embedding) + 1e-9
        denom = np.maximum(embedding_norms * query_norm, 1e-9)
        semantic_scores = embeddings @ query_embedding / denom

    lexical_norm = normalize_scores(lexical_scores.copy())
    semantic_norm = normalize_scores(semantic_scores.copy())
    combined = (1 - semantic_weight) * lexical_norm + semantic_weight * semantic_norm

    if k >= combined.size:
        top_indices = np.argsort(combined)[::-1]
    else:
        top_indices = np.argpartition(combined, -k)[-k:]
        top_indices = top_indices[np.argsort(combined[top_indices])[::-1]]

    results: List[Dict[str, float]] = []
    for idx in top_indices:
        results.append(
            {
                "index": int(idx),
                "score": float(combined[idx]),
                "lexical_score": float(lexical_scores[idx]),
                "semantic_score": float(semantic_scores[idx]),
                "lexical_norm": float(lexical_norm[idx]),
                "semantic_norm": float(semantic_norm[idx]),
            }
        )
    return results, query_embedding


def rerank_with_specter(
    query: str,
    top_hits: List[Dict[str, float]],
    contexts: List[dict],
    *,
    enabled: bool,
) -> Tuple[List[Dict[str, float]], List[dict]]:
    if not enabled or not contexts:
        return top_hits, contexts

    try:
        rerank_vectors = encode_rerank([query] + [ctx["text"] for ctx in contexts])
    except Exception as exc:  # pragma: no cover - model load errors
        print(f"[WARN] Specter2 rerank failed: {exc}; falling back to hybrid scores.")
        return top_hits, contexts

    query_vec = rerank_vectors[0]
    doc_vecs = rerank_vectors[1:]
    scores = doc_vecs @ query_vec
    boosts = np.array([hit.get("numeric_boost", 0.0) for hit in top_hits])
    adjusted_scores = scores + boosts
    base_scores = np.array([hit["score"] for hit in top_hits])
    base_norm = normalize_scores(base_scores.copy())
    rerank_norm = normalize_scores(adjusted_scores.copy())
    blended_scores = 0.7 * base_norm + 0.3 * rerank_norm
    order = np.argsort(blended_scores)[::-1]

    reordered_hits: List[Dict[str, float]] = []
    reordered_contexts: List[dict] = []
    for idx in order:
        hit = dict(top_hits[idx])
        hit["rerank_score"] = float(scores[idx])
        hit["rerank_adjusted_score"] = float(adjusted_scores[idx])
        hit["final_score"] = float(blended_scores[idx])
        reordered_hits.append(hit)
        reordered_contexts.append(contexts[idx])

    return reordered_hits, reordered_contexts


def filter_short_chunks(
    top_hits: List[Dict[str, float]],
    contexts: List[dict],
    *,
    min_words: int,
    max_results: int,
) -> Tuple[List[Dict[str, float]], List[dict]]:
    filtered_hits: List[Dict[str, float]] = []
    filtered_contexts: List[dict] = []

    for hit, context in zip(top_hits, contexts):
        word_count = len(context["text"].split())
        boost = hit.get("numeric_boost", 0.0)
        if word_count < min_words and boost <= 0:
            continue

        if word_count < min_words and boost > 0:
            hit["retained_short"] = True

        filtered_hits.append(hit)
        filtered_contexts.append(context)

        if len(filtered_hits) >= max_results:
            break

    return filtered_hits, filtered_contexts


def ensure_keyword_tables(
    selected_hits: List[Dict[str, float]],
    selected_contexts: List[dict],
    all_hits: List[Dict[str, float]],
    all_contexts: List[dict],
    *,
    max_results: int,
) -> Tuple[List[Dict[str, float]], List[dict]]:
    seen_ids = {ctx["chunk_id"] for ctx in selected_contexts}
    combined = list(zip(selected_hits, selected_contexts))
    essential_pairs: List[Tuple[Dict[str, float], dict]] = []
    for hit, ctx in zip(all_hits, all_contexts):
        if hit.get("table_keyword_hits"):
            essential_pairs.append((hit, ctx))

    changes_made = False
    for hit, ctx in essential_pairs:
        chunk_id = ctx["chunk_id"]
        if chunk_id in seen_ids:
            continue
        combined.append((hit, ctx))
        seen_ids.add(chunk_id)
        changes_made = True

    if not changes_made and len(combined) <= max_results:
        return [item[0] for item in combined], [item[1] for item in combined]

    def is_essential(pair: Tuple[Dict[str, float], dict]) -> bool:
        return bool(pair[0].get("table_keyword_hits"))

    while len(combined) > max_results:
        removable = [pair for pair in combined if not is_essential(pair)]
        if not removable:
            break
        lowest = min(removable, key=lambda pair: pair[0]["score"])
        combined.remove(lowest)

    if len(combined) > max_results:
        combined.sort(key=lambda pair: pair[0]["score"], reverse=True)
        combined = combined[:max_results]

    selected_hits_out, selected_contexts_out = zip(*combined) if combined else ([], [])
    return list(selected_hits_out), list(selected_contexts_out)


def summarize_with_gemini(query: str, contexts: List[dict]) -> Tuple[str, str, str]:
    model_name = os.getenv("GEMINI_MODEL", "gemini-2.0-flash")

    context_snippets = []
    for idx, ctx in enumerate(contexts, start=1):
        provenance = ctx.get("provenance", [])
        prov_strings = []
        for prov in provenance:
            page = prov.get("page")
            coords = prov.get("coordinates")
            prov_strings.append(
                f"page={page}, coords={coords}" if coords else f"page={page}"
            )
        prov_text = "; ".join(prov_strings) if prov_strings else "unknown provenance"
        context_snippets.append(
            f"Context {idx}:\nDoc ID: {ctx['doc_id']} | Folder: {ctx['metadata'].get('folder', 'n/a')}\n"
            f"Provenance: {prov_text}\n"
            f"Text: {ctx['text']}"
        )

    system_prompt = (
        "You are a retrieval-augmented assistant. Use only the supplied contexts to answer the question. "
        "Quote directly when helpful and always cite Doc ID and page. "
        "If the contexts do not answer the question, say so explicitly."
    )
    user_prompt = (
        "\n\n".join(context_snippets)
        + f"\n\nQuestion: {query}\n"
        "Respond with a concise paragraph followed by bullet citations in the format [Doc ID | page]."
    )

    model = genai.GenerativeModel(model_name, system_instruction=system_prompt)
    response = model.generate_content(user_prompt)
    return system_prompt, user_prompt, response.text


def write_markdown(
    query: str,
    top_hits: List[Dict[str, float]],
    contexts: List[dict],
    system_prompt: str,
    user_prompt: str,
    response: str,
    output_path: Path,
) -> None:
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H-%M-%SZ")
    lines = [f"# Query Log — {timestamp}", "", "## Question", "", query, ""]

    lines.extend(["## Retrieved Chunks", ""])
    for rank, (item, context) in enumerate(zip(top_hits, contexts), start=1):
        provenance = context.get("provenance", [])
        prov_lines = []
        for prov in provenance:
            coords = prov.get("coordinates")
            coord_str = f"coords={coords}" if coords else "coords=unknown"
            prov_lines.append(
                f"- page={prov.get('page')} {coord_str} charspan={prov.get('charspan')}"
            )
        prov_block = "\n".join(prov_lines) if prov_lines else "- (no provenance recorded)"
        extra_lines = [
            [
                f"{rank}. doc_id: `{context['doc_id']}`",
                f"   - combined_score: {item['score']:.4f}",
                f"   - lexical_score: {item['lexical_score']:.4f} (norm={item['lexical_norm']:.3f})",
                f"   - semantic_score: {item['semantic_score']:.4f} (norm={item['semantic_norm']:.3f})",
            ]
        ]
        if "rerank_score" in item:
            extra_lines[0].append(f"   - rerank_score: {item['rerank_score']:.4f}")
        if "rerank_adjusted_score" in item:
            extra_lines[0].append(f"   - rerank_adjusted: {item['rerank_adjusted_score']:.4f}")
        if "final_score" in item:
            extra_lines[0].append(f"   - final_blended_score: {item['final_score']:.4f}")
        if item.get("numeric_boost", 0.0) > 0:
            extra_lines[0].append(f"   - numeric_boost: {item['numeric_boost']:.4f}")
        if item.get("schema_boost", 0.0) > 0:
            extra_lines[0].append(f"   - schema_boost: {item['schema_boost']:.4f}")
        if item.get("entity_boost", 0.0) > 0:
            extra_lines[0].append(f"   - entity_boost: {item['entity_boost']:.4f}")
        if item.get("retained_short"):
            extra_lines[0].append("   - note: retained short chunk due to numeric signal")
        if item.get("table_sibling"):
            source_chunk = item.get("table_source_chunk", "unknown")
            extra_lines[0].append(f"   - note: table sibling for `{source_chunk}`")
        meta = context.get("metadata", {})
        title = meta.get("title")
        authors = meta.get("authors")
        journal = meta.get("journal")
        year = meta.get("year")
        doi = meta.get("doi")
        meta_lines = [
            f"   - chunk_id: `{context['chunk_id']}`",
            f"   - folder: {meta.get('folder', 'n/a')}",
        ]
        if title:
            meta_lines.append(f"   - title: {title}")
        if authors:
            meta_lines.append(f"   - authors: {authors}")
        if journal:
            meta_lines.append(f"   - journal: {journal}")
        if year:
            meta_lines.append(f"   - year: {year}")
        if doi:
            meta_lines.append(f"   - doi: {doi}")
        
        # Add structured data to log
        if "quantitative_results" in item:
            meta_lines.append("   - quantitative_results:")
            for res in item["quantitative_results"]:
                meta_lines.append(f"     - {res}")
        if "experimental_conditions" in item:
            meta_lines.append("   - experimental_conditions:")
            for cond in item["experimental_conditions"]:
                meta_lines.append(f"     - {cond}")

        meta_lines.extend(
            [
                f"   - provenance:\n{indent(prov_block, '     ')}",
                "",
                "   ```",
                indent(context["text"], "   "),
                "   ```",
                "",
            ]
        )
        extra_lines[0].extend(meta_lines)
        for block in extra_lines:
            lines.extend(block)

    lines.extend(
        [
            "## Gemini Prompt",
            "",
            "### System",
            "",
            "```",
            system_prompt,
            "```",
            "",
            "### User",
            "",
            "```",
            user_prompt,
            "```",
            "",
        ]
    )

    lines.extend(["## Gemini Answer", "", "```", response, "```", ""])

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Hybrid TF-IDF + Gemini query")
    parser.add_argument("query", help="User question to answer")
    parser.add_argument("--top-k", type=int, default=5, help="Number of chunks to return after filtering")
    parser.add_argument(
        "--top-k-prose",
        type=int,
        default=None,
        help="Number of prose (non-table) chunks to include in the prose log (defaults to --top-k)",
    )
    parser.add_argument(
        "--top-k-tables",
        type=int,
        default=None,
        help="Number of table chunks to include in the table log (defaults to --top-k)",
    )
    parser.add_argument(
        "--initial-k",
        type=int,
        default=None,
        help="Initial candidate pool before filtering (defaults to top-k).",
    )
    parser.add_argument(
        "--spectre-k",
        type=int,
        default=100,
        help="Number of top candidates to process after Specter2 reranking.",
    )
    parser.add_argument(
        "--min-words",
        type=int,
        default=35,
        help="Minimum number of words required for a chunk to be retained.",
    )
    parser.add_argument(
        "--log",
        type=str,
        default=None,
        help="Optional base path for markdown logs. Defaults to query_working_dir/timestamp_(prose|tables).md",
    )
    parser.add_argument(
        "--log-prose",
        type=str,
        default=None,
        help="Optional path for the prose (non-table) markdown log.",
    )
    parser.add_argument(
        "--log-tables",
        type=str,
        default=None,
        help="Optional path for the table markdown log.",
    )
    parser.add_argument(
        "--semantic-weight",
        type=float,
        default=0.5,
        help="Weight assigned to semantic similarity in score fusion (0-1).",
    )
    parser.add_argument(
        "--no-rerank",
        action="store_true",
        help="Disable Specter2 reranking of hybrid results.",
    )
    parser.add_argument(
        "--skip-llm",
        action="store_true",
        help="Skip LLM summarization and only log retrieved chunks.",
    )
    parser.add_argument(
        "--filter-doc-id",
        action="append",
        default=None,
        help="Filter results to only include chunks from specified document ID(s) (repeatable).",
    )
    args = parser.parse_args()

    load_dotenv(ROOT_DIR / ".env")
    api_key = os.getenv("GOOGLE_API_KEY")
    use_llm = not args.skip_llm
    if use_llm:
        if not api_key:
            raise RuntimeError("GOOGLE_API_KEY missing; populate .env or use --skip-llm.")
        genai.configure(api_key=api_key)
    else:
        if not api_key:
            logging.info("GOOGLE_API_KEY not set; running without LLM summarization (--skip-llm).")

    chunks = load_chunks()
    doc_index_map: Dict[str, List[int]] = {}
    chunk_position_map: Dict[int, int] = {}
    for idx, chunk in enumerate(chunks):
        doc_indices = doc_index_map.setdefault(chunk["doc_id"], [])
        doc_indices.append(idx)
        chunk_position_map[idx] = len(doc_indices) - 1
    vectorizer, matrix = load_vector_store()
    embeddings, embedding_norms = load_embeddings()

    initial_k = args.initial_k or args.top_k
    if initial_k < args.top_k:
        initial_k = args.top_k

    top_k_prose = args.top_k_prose or args.top_k
    top_k_tables = args.top_k_tables or args.top_k

    top_hits, _ = hybrid_top_k(
        args.query,
        vectorizer,
        matrix,
        embeddings,
        embedding_norms,
        initial_k,
        semantic_weight=args.semantic_weight,
    )
    contexts = [chunks[item["index"]] for item in top_hits]

    top_hits, contexts = apply_numeric_boost(top_hits, contexts, args.query)

    # Apply doc_id filtering if requested
    if args.filter_doc_id:
        filter_doc_ids = set(args.filter_doc_id)
        filtered_pairs = [
            (hit, ctx) for hit, ctx in zip(top_hits, contexts)
            if ctx.get("doc_id") in filter_doc_ids
        ]
        if filtered_pairs:
            top_hits, contexts = zip(*filtered_pairs)
            top_hits, contexts = list(top_hits), list(contexts)
        else:
            print(f"WARNING: No results found for doc_id filter: {', '.join(filter_doc_ids)}")
            top_hits, contexts = [], []

    top_hits, contexts = rerank_with_specter(
        args.query,
        top_hits,
        contexts,
        enabled=not args.no_rerank,
    )

    # Prune to spectre_k before further processing
    if len(top_hits) > args.spectre_k:
        top_hits = top_hits[:args.spectre_k]
        contexts = contexts[:args.spectre_k]

    # Apply schema extraction and boosting
    top_hits, contexts = apply_schema_boost(top_hits, contexts)

    top_hits, contexts = expand_with_table_siblings(
        top_hits,
        contexts,
        chunks,
        doc_index_map,
        chunk_position_map,
        query=args.query,
    )

    filtered_hits, filtered_contexts = filter_short_chunks(
        top_hits,
        contexts,
        min_words=args.min_words,
        max_results=args.top_k,
    )

    if not filtered_hits:
        filtered_hits, filtered_contexts = top_hits[: args.top_k], contexts[: args.top_k]

    filtered_hits, filtered_contexts = ensure_keyword_tables(
        filtered_hits,
        filtered_contexts,
        top_hits,
        contexts,
        max_results=args.top_k,
    )

    combined_pairs = list(zip(filtered_hits, filtered_contexts))

    def is_table_pair(pair: Tuple[Dict[str, float], dict]) -> bool:
        hit, _ = pair
        return hit.get("table_sibling") or hit.get("table_head_boost") or hit.get("table_keyword_boost")

    table_pairs = [pair for pair in combined_pairs if is_table_pair(pair)]
    prose_pairs = [pair for pair in combined_pairs if not is_table_pair(pair)]

    prose_pairs.sort(key=lambda pair: pair[0]["score"], reverse=True)
    table_pairs.sort(key=lambda pair: pair[0]["score"], reverse=True)

    prose_pairs = prose_pairs[:top_k_prose]
    table_pairs = table_pairs[:top_k_tables]

    def print_bucket(title: str, pairs: List[Tuple[Dict[str, float], dict]]) -> None:
        print(title)
        if not pairs:
            print("  (no results)")
            return
        for rank, (item, ctx) in enumerate(pairs, start=1):
            chunk = ctx
            page = chunk["provenance"][0].get("page") if chunk.get("provenance") else "n/a"
            base_msg = (
                f"{rank}. score={item['score']:.4f} doc={chunk['doc_id']} chunk={chunk['chunk_id']} page={page} "
                f"(lex={item['lexical_norm']:.3f}, sem={item['semantic_norm']:.3f})"
            )
            if "rerank_score" in item:
                base_msg += f", rerank={item['rerank_score']:.4f}"
            if item.get("numeric_boost"):
                base_msg += f", boost={item['numeric_boost']:.4f}"
            if item.get("schema_boost"):
                base_msg += f", schema_boost={item['schema_boost']:.4f}"
            if item.get("entity_boost"):
                base_msg += f", entity_boost={item['entity_boost']:.4f}"
            if item.get("table_head_boost"):
                base_msg += f", table-head={item['table_head_boost']:.4f}"
            if item.get("table_keyword_boost"):
                base_msg += f", table-keywords={item['table_keyword_boost']:.4f}"
            if item.get("table_sibling"):
                base_msg += ", table-sibling"
            if item.get("retained_short"):
                base_msg += ", retained-short"
            print(base_msg)
            meta = chunk.get("metadata", {})
            extra_bits: List[str] = []
            if meta.get("title"):
                extra_bits.append(f"      title: {meta['title']}")
            if meta.get("authors"):
                extra_bits.append(f"      authors: {meta['authors']}")
            if meta.get("journal"):
                extra_bits.append(f"      journal: {meta['journal']}")
            if meta.get("year"):
                extra_bits.append(f"      year: {meta['year']}")
            if meta.get("doi"):
                extra_bits.append(f"      doi: {meta['doi']}")
            if extra_bits:
                for line in extra_bits:
                    print(line)

    print_bucket("Top prose chunks:", prose_pairs)
    print("")
    print_bucket("Top table chunks:", table_pairs)

    prose_hits = [pair[0] for pair in prose_pairs]
    prose_contexts = [pair[1] for pair in prose_pairs]
    table_hits = [pair[0] for pair in table_pairs]
    table_contexts = [pair[1] for pair in table_pairs]

    system_prompt = "LLM summarization skipped (--skip-llm)."
    user_prompt = ""
    answer = "(LLM summarization disabled.)"
    if use_llm:
        try:
            system_prompt, user_prompt, answer = summarize_with_gemini(args.query, filtered_contexts)
            print("\nAnswer:\n", answer)
        except Exception as exc:  # pragma: no cover - network or quota issues
            logging.warning("LLM summarization failed: %s", exc)
            answer = f"(LLM summarization failed: {exc})"
            system_prompt = "LLM summarization failed; see answer text."
            user_prompt = ""
    else:
        print("\nAnswer generation skipped (--skip-llm).")

    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    default_dir = ROOT_DIR / "query_working_dir"

    def compose_output_path(explicit: str | None, suffix: str) -> Path:
        if explicit:
            return Path(explicit)
        if args.log:
            base_path = Path(args.log)
            if base_path.suffix:
                return base_path.with_name(f"{base_path.stem}_{suffix}{base_path.suffix}")
            return base_path.with_name(f"{base_path.name}_{suffix}")
        return default_dir / f"query_{timestamp}_{suffix}.md"

    prose_path = compose_output_path(args.log_prose, "prose")
    tables_path = compose_output_path(args.log_tables, "tables")

    write_markdown(
        args.query,
        prose_hits,
        prose_contexts,
        system_prompt,
        user_prompt,
        answer,
        prose_path,
    )

    write_markdown(
        args.query,
        table_hits,
        table_contexts,
        system_prompt,
        user_prompt,
        answer,
        tables_path,
    )

    print(f"\nProse log written to {prose_path}")
    print(f"Table log written to {tables_path}")


if __name__ == "__main__":
    main()
