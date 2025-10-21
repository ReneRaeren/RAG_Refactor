"""Score preprocessed sections using TF-IDF to keep the most informative paragraphs."""
from __future__ import annotations

import argparse
import json
import statistics
from pathlib import Path
from typing import List

import joblib
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer


DEFAULT_VECTORIZER_PATH = Path("lightRAG_store/vector_store/tfidf_vectorizer.joblib")


def load_vectorizer(path: Path) -> TfidfVectorizer:
    if not path.exists():
        raise FileNotFoundError(
            f"TF-IDF vectorizer not found at {path}. "
            "Run `python scripts/build_tfidf_store.py` first."
        )
    vectorizer: TfidfVectorizer = joblib.load(path)
    return vectorizer


def split_paragraphs(text: str) -> List[str]:
    paragraphs = []
    buffer: List[str] = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped:
            if buffer:
                paragraphs.append(" ".join(buffer).strip())
                buffer.clear()
            continue
        buffer.append(stripped)
    if buffer:
        paragraphs.append(" ".join(buffer).strip())
    return paragraphs or [text.strip()]


def score_section(
    paragraphs: List[str],
    vectorizer: TfidfVectorizer,
    top_k: int,
    percentile: float,
) -> List[dict]:
    if not paragraphs:
        return []

    matrix = vectorizer.transform(paragraphs)
    scores = np.array([np.linalg.norm(row.data) for row in matrix])

    if len(paragraphs) <= top_k:
        keep_flags = np.array([True] * len(paragraphs))
    else:
        threshold = np.percentile(scores, percentile)
        top_indices = set(np.argsort(scores)[::-1][:top_k])
        keep_flags = np.array(
            [(idx in top_indices) or (score >= threshold) for idx, score in enumerate(scores)]
        )

        # Ensure at least one paragraph survives
        if not keep_flags.any():
            keep_flags[np.argmax(scores)] = True

    return [
        {
            "text": paragraphs[idx],
            "score": float(scores[idx]),
            "keep": bool(keep_flags[idx]),
        }
        for idx in range(len(paragraphs))
    ]


def process_document(
    derived_path: Path,
    vectorizer: TfidfVectorizer,
    top_k: int,
    percentile: float,
) -> dict:
    data = json.loads(derived_path.read_text(encoding="utf-8"))
    sections = data.get("sections", [])

    scored_sections = []
    for section in sections:
        paragraphs = split_paragraphs(section.get("text", ""))
        scored = score_section(paragraphs, vectorizer, top_k=top_k, percentile=percentile)
        scored_sections.append(
            {
                "heading": section.get("heading"),
                "tag": section.get("tag"),
                "paragraphs": scored,
                "paragraphs_total": len(paragraphs),
                "paragraphs_kept": sum(1 for entry in scored if entry["keep"]),
            }
        )

    kept_counts = [sec["paragraphs_kept"] for sec in scored_sections if sec["paragraphs_total"]]
    stats = {
        "paragraphs_total": int(sum(sec["paragraphs_total"] for sec in scored_sections)),
        "paragraphs_kept": int(sum(kept_counts)),
        "median_kept_per_section": float(statistics.median(kept_counts)) if kept_counts else 0.0,
    }

    return {
        "doc_id": data.get("doc_id"),
        "source_path": data.get("source_path"),
        "sections": scored_sections,
        "stats": stats,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Score preprocessed sections with TF-IDF to select relevant paragraphs."
    )
    parser.add_argument(
        "--derived-dir",
        type=Path,
        default=Path("derived_docs"),
        help="Directory containing preprocessed section JSON files.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("scored_docs"),
        help="Directory to store scored section JSON files.",
    )
    parser.add_argument(
        "--vectorizer",
        type=Path,
        default=DEFAULT_VECTORIZER_PATH,
        help="Path to the fitted TF-IDF vectorizer joblib file.",
    )
    parser.add_argument(
        "--top-k",
        type=int,
        default=2,
        help="Always keep the top K paragraphs per section (default: 2).",
    )
    parser.add_argument(
        "--percentile",
        type=float,
        default=40.0,
        help="Also keep paragraphs scoring above this percentile (default: 40).",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=None,
        help="Process only the first N documents (for testing).",
    )
    args = parser.parse_args()

    vectorizer = load_vectorizer(args.vectorizer)
    args.output_dir.mkdir(parents=True, exist_ok=True)

    processed = 0
    for derived_path in sorted(args.derived_dir.glob("*.json")):
        if args.limit is not None and processed >= args.limit:
            break
        scored = process_document(
            derived_path,
            vectorizer=vectorizer,
            top_k=args.top_k,
            percentile=args.percentile,
        )
        output_path = args.output_dir / derived_path.name
        output_path.write_text(json.dumps(scored, ensure_ascii=False, indent=2), encoding="utf-8")
        processed += 1

    print(
        f"Scored {processed} documents into {args.output_dir} "
        f"(top_k={args.top_k}, percentile={args.percentile})"
    )


if __name__ == "__main__":
    main()
