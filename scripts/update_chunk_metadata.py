"""Append new chunk metadata rows for recently ingested documents."""
from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Sequence

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.vector_store_incremental_utils import ChunkRecord, collect_new_chunk_records


@dataclass
class AppendSummary:
    written: int
    manifest_path: Path | None


def _ensure_trailing_newline(path: Path) -> None:
    if not path.exists() or path.stat().st_size == 0:
        return
    with path.open("rb") as handle:
        handle.seek(-1, os.SEEK_END)
        last = handle.read(1)
    if last not in (b"\n", b"\r"):
        with path.open("a", encoding="utf-8") as handle:
            handle.write("\n")


def _write_manifest(records: Sequence[ChunkRecord], manifest_path: Path) -> None:
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest = {
        "chunk_count": len(records),
        "chunks": [{"chunk_id": item.chunk_id, "doc_id": item.doc_id} for item in records],
    }
    with manifest_path.open("w", encoding="utf-8") as handle:
        json.dump(manifest, handle, indent=2, ensure_ascii=False)


def append_chunk_metadata(
    records: Sequence[ChunkRecord],
    *,
    metadata_path: Path,
    backup: bool = True,
    manifest_path: Path | None = None,
) -> AppendSummary:
    if not records:
        return AppendSummary(written=0, manifest_path=None)

    metadata_path.parent.mkdir(parents=True, exist_ok=True)
    if backup and metadata_path.exists():
        backup_path = metadata_path.with_suffix(metadata_path.suffix + ".bak")
        shutil.copy2(metadata_path, backup_path)

    _ensure_trailing_newline(metadata_path)

    with metadata_path.open("a", encoding="utf-8") as handle:
        for record in records:
            payload = {
                "chunk_id": record.chunk_id,
                "doc_id": record.doc_id,
                "text": record.text,
                "metadata": record.metadata,
                "provenance": record.provenance,
            }
            handle.write(json.dumps(payload, ensure_ascii=False) + "\n")

    manifest_written: Path | None = None
    if manifest_path:
        _write_manifest(records, manifest_path)
        manifest_written = manifest_path

    return AppendSummary(written=len(records), manifest_path=manifest_written)


def parse_args(argv: Iterable[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--doc-id",
        action="append",
        required=True,
        help="Document identifier to append (repeatable).",
    )
    parser.add_argument(
        "--working-dir",
        type=Path,
        default=PROJECT_ROOT / "rag_storage",
        help="LightRAG working directory containing kv_store JSON files.",
    )
    parser.add_argument(
        "--vector-store-dir",
        type=Path,
        default=PROJECT_ROOT / "lightRAG_store" / "vector_store",
        help="Directory holding chunk_metadata.jsonl and related artefacts.",
    )
    parser.add_argument(
        "--manifest",
        type=Path,
        help="Optional path to write a manifest of appended chunk IDs.",
    )
    parser.add_argument(
        "--no-backup",
        action="store_true",
        help="Skip writing chunk_metadata.jsonl.bak before appending.",
    )
    return parser.parse_args(argv)


def main(argv: Iterable[str] | None = None) -> int:
    args = parse_args(argv)
    metadata_path = args.vector_store_dir / "chunk_metadata.jsonl"
    doc_metadata_path = args.vector_store_dir / "doc_bibliography_metadata.json"

    collection = collect_new_chunk_records(
        args.doc_id,
        working_dir=args.working_dir,
        metadata_path=metadata_path,
        doc_metadata_path=doc_metadata_path,
    )

    if collection.missing_doc_ids:
        missing = ", ".join(collection.missing_doc_ids)
        print(f"ERROR: Missing doc status for: {missing}", file=sys.stderr)
        return 2

    if collection.missing_chunks:
        print("ERROR: Some chunk IDs were not found in the text chunk store:", file=sys.stderr)
        for doc_id, chunk_ids in collection.missing_chunks.items():
            if not chunk_ids:
                continue
            joined = ", ".join(chunk_ids)
            print(f"  - {doc_id}: {joined}", file=sys.stderr)
        return 3

    if not collection.records:
        skipped = sum(collection.skipped_existing.values())
        print(
            f"No new chunk metadata to append. Skipped {skipped} existing chunk IDs.",
        )
        return 0

    summary = append_chunk_metadata(
        collection.records,
        metadata_path=metadata_path,
        backup=not args.no_backup,
        manifest_path=args.manifest,
    )

    doc_counts = ", ".join(
        f"{doc_id}={count}"
        for doc_id, count in sorted(collection.chunk_counts.items())
    )
    print(
        f"Appended {summary.written} chunk metadata rows "
        f"({doc_counts}).",
    )
    if collection.skipped_existing:
        skipped = ", ".join(
            f"{doc_id}={count}" for doc_id, count in sorted(collection.skipped_existing.items())
        )
        print(f"Skipped existing chunk IDs already present: {skipped}")
    if summary.manifest_path:
        print(f"Manifest written to {summary.manifest_path}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
