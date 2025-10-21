"""Utility for transforming Docling outputs into LightRAG ingestion payloads.

The script scans docling output folders, compiles chunk metadata, and writes
JSON Lines payloads under `lightRAG_store/ingest_batches`. Integrate the
resulting file with LightRAG's ingestion command or SDK of choice.
"""
from __future__ import annotations

import csv
import json
import logging
import os
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable, List, Optional

from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT_DIR / "data" / "pdf_manifest.csv"
DOCLING_OUTPUT_DIR = ROOT_DIR / "data" / "docling_out"
BATCH_OUTPUT_DIR = ROOT_DIR / "lightRAG_store" / "ingest_batches"
EVIDENCE_LOG = ROOT_DIR / "evidence_logs" / "ingest_batches.csv"


@dataclass
class ManifestEntry:
    """Represents a row from the Docling manifest."""

    folder: str
    relative_path: str
    doi: str
    title: str
    last_modified: str
    status: str

    @property
    def stem(self) -> str:
        filename = Path(self.relative_path).name
        return filename.rsplit(".", 1)[0]

    @property
    def docling_dir(self) -> Path:
        return DOCLING_OUTPUT_DIR / self.stem


def iter_manifest_entries(manifest: Path) -> Iterable[ManifestEntry]:
    with manifest.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            if not row.get("relative_path"):
                continue
            yield ManifestEntry(
                folder=row.get("folder", "").strip(),
                relative_path=row.get("relative_path", "").strip(),
                doi=row.get("doi", "").strip(),
                title=row.get("title", "").strip(),
                last_modified=row.get("last_modified", "").strip(),
                status=row.get("status", "").strip(),
            )


def load_docling_json(doc_dir: Path) -> Optional[dict]:
    """Load the canonical Docling JSON artifact for a document."""
    candidates = list(doc_dir.glob("*.json"))
    if not candidates:
        logging.warning("No Docling JSON found in %s", doc_dir)
        return None

    preferred = doc_dir / f"{doc_dir.name}.json"
    target = preferred if preferred.exists() else candidates[0]
    try:
        return json.loads(target.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        logging.error("Failed to parse Docling JSON %s: %s", target, exc)
        return None


MIN_CHARS = 80


def extract_chunks(doc_json: dict) -> List[dict]:
    """Extract chunk text and provenance metadata from Docling JSON."""
    chunks: List[dict] = []
    for item in doc_json.get("texts") or []:
        text = (item.get("text") or "").strip()
        if not text or len(text) < MIN_CHARS:
            continue

        provenance = []
        for prov in item.get("prov") or []:
            bbox = prov.get("bbox") or {}
            provenance.append(
                {
                    "page": prov.get("page_no"),
                    "coordinates": bbox,
                    "charspan": prov.get("charspan"),
                    "coord_origin": bbox.get("coord_origin"),
                }
            )

        chunks.append(
            {
                "chunk_id": item.get("self_ref"),
                "text": text,
                "label": item.get("label"),
                "content_layer": item.get("content_layer"),
                "provenance": provenance,
            }
        )
    return chunks


def document_metadata(entry: ManifestEntry) -> dict[str, str]:
    return {
        "folder": entry.folder,
        "relative_path": entry.relative_path,
        "doi": entry.doi,
        "title": entry.title,
        "last_modified": entry.last_modified,
        "status": entry.status,
    }


def ensure_dirs() -> None:
    BATCH_OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    EVIDENCE_LOG.parent.mkdir(parents=True, exist_ok=True)
    if not EVIDENCE_LOG.exists():
        EVIDENCE_LOG.write_text("batch_id,file_path,item_count\n", encoding="utf-8")


def write_batch(entries: List[dict]) -> Path:
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    batch_path = BATCH_OUTPUT_DIR / f"docling_batch_{timestamp}.jsonl"
    with batch_path.open("w", encoding="utf-8") as handle:
        for entry in entries:
            handle.write(json.dumps(entry, ensure_ascii=False) + "\n")
    with EVIDENCE_LOG.open("a", encoding="utf-8") as handle:
        handle.write(f"{timestamp},{batch_path},{len(entries)}\n")
    return batch_path


def build_payload(manifest_entries: Iterable[ManifestEntry]) -> List[dict]:
    payload: List[dict] = []
    for entry in manifest_entries:
        doc_dir = entry.docling_dir
        if not doc_dir.exists():
            logging.warning("Docling output missing for %s", entry.relative_path)
            continue
        doc_json = load_docling_json(doc_dir)
        if not doc_json:
            continue

        chunks = extract_chunks(doc_json)
        if not chunks:
            logging.warning("No textual chunks found for %s", entry.relative_path)
            continue

        payload.append(
            {
                "doc_id": entry.stem,
                "source_path": entry.relative_path,
                "metadata": document_metadata(entry),
                "chunks": chunks,
            }
        )
    return payload


def main() -> None:
    load_dotenv()
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")

    if not MANIFEST_PATH.exists():
        raise FileNotFoundError(f"Manifest not found at {MANIFEST_PATH}")

    ensure_dirs()
    entries = list(iter_manifest_entries(MANIFEST_PATH))
    if not entries:
        logging.warning("Manifest contains no entries. Nothing to ingest.")
        return

    payload = build_payload(entries)
    if not payload:
        logging.warning("No Docling outputs were found for ingestion.")
        return

    batch_path = write_batch(payload)
    logging.info("Wrote LightRAG ingestion batch: %s", batch_path)


if __name__ == "__main__":
    main()
