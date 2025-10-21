"""Merge bibliographic metadata into chunk_metadata.jsonl."""
from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
import tempfile
from pathlib import Path
from typing import Dict, Iterable, Mapping

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


def parse_args(argv: Iterable[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--doc-id",
        action="append",
        help="Document identifier to update (repeatable). Default: all docs found in metadata source.",
    )
    parser.add_argument(
        "--vector-store-dir",
        type=Path,
        default=PROJECT_ROOT / "lightRAG_store" / "vector_store",
        help="Directory holding chunk_metadata.jsonl and doc_bibliography_metadata.json.",
    )
    parser.add_argument(
        "--metadata-source",
        type=Path,
        help="Alternative metadata JSON file to merge (defaults to doc_bibliography_metadata.json).",
    )
    parser.add_argument(
        "--no-backup",
        action="store_true",
        help="Skip writing chunk_metadata.jsonl.bak before updating.",
    )
    return parser.parse_args(argv)


def _load_doc_metadata(path: Path) -> Mapping[str, Mapping[str, object]]:
    if not path.exists():
        raise FileNotFoundError(f"Missing bibliographic metadata file: {path}")
    with path.open(encoding="utf-8") as handle:
        payload = json.load(handle)
    if not isinstance(payload, Mapping):
        raise ValueError(f"Expected a mapping at {path}, got {type(payload)}")
    return payload  # type: ignore[return-value]


def enrich_chunk_metadata(
    *,
    chunk_metadata_path: Path,
    doc_metadata: Mapping[str, Mapping[str, object]],
    target_doc_ids: Iterable[str],
    backup: bool = True,
) -> Dict[str, int]:
    targets = {doc_id for doc_id in target_doc_ids if doc_id in doc_metadata}
    if not targets:
        raise ValueError("No overlapping doc IDs found between metadata source and chunk metadata.")

    if backup and chunk_metadata_path.exists():
        backup_path = chunk_metadata_path.with_suffix(chunk_metadata_path.suffix + ".bak")
        shutil.copy2(chunk_metadata_path, backup_path)

    counts: Dict[str, int] = {doc_id: 0 for doc_id in targets}

    with tempfile.NamedTemporaryFile(
        dir=chunk_metadata_path.parent, suffix=".tmp", delete=False, mode="w", encoding="utf-8"
    ) as tmp_file:
        tmp_path = Path(tmp_file.name)
        with chunk_metadata_path.open(encoding="utf-8") as source:
            for line in source:
                stripped = line.strip()
                if not stripped:
                    tmp_file.write(line)
                    continue
                try:
                    record = json.loads(stripped)
                except json.JSONDecodeError:
                    tmp_file.write(line)
                    continue
                doc_id = record.get("doc_id")
                if isinstance(doc_id, str) and doc_id in targets:
                    metadata = record.get("metadata")
                    if not isinstance(metadata, dict):
                        metadata = {}
                    metadata.update(doc_metadata[doc_id])
                    record["metadata"] = metadata
                    counts[doc_id] += 1
                    tmp_file.write(json.dumps(record, ensure_ascii=False) + "\n")
                else:
                    tmp_file.write(line)

    os.replace(tmp_path, chunk_metadata_path)
    return counts


def main(argv: Iterable[str] | None = None) -> int:
    args = parse_args(argv)
    vector_store_dir = args.vector_store_dir
    chunk_metadata_path = vector_store_dir / "chunk_metadata.jsonl"
    metadata_source = (
        args.metadata_source
        if args.metadata_source
        else vector_store_dir / "doc_bibliography_metadata.json"
    )

    doc_metadata = _load_doc_metadata(metadata_source)
    target_ids = args.doc_id or list(doc_metadata.keys())
    missing = [doc_id for doc_id in target_ids if doc_id not in doc_metadata]
    if missing:
        missing_joined = ", ".join(missing)
        print(f"ERROR: Missing bibliographic metadata for: {missing_joined}", file=sys.stderr)
        return 2

    counts = enrich_chunk_metadata(
        chunk_metadata_path=chunk_metadata_path,
        doc_metadata=doc_metadata,
        target_doc_ids=target_ids,
        backup=not args.no_backup,
    )

    for doc_id, count in sorted(counts.items()):
        print(f"{doc_id}: updated {count} chunk rows.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

