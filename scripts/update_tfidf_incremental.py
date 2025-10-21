"""Append TF-IDF matrix rows for newly ingested LightRAG chunks."""
from __future__ import annotations

import argparse
import os
import sys
import tempfile
from pathlib import Path
from typing import Iterable, Sequence

import joblib
from scipy import sparse

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.vector_store_incremental_utils import (
    ChunkRecord,
    collect_new_chunk_records,
)


def _write_atomic_joblib(obj: object, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(
        dir=path.parent, suffix=".tmp", delete=False
    ) as tmp_file:
        tmp_path = Path(tmp_file.name)
    try:
        joblib.dump(obj, tmp_path)
        os.replace(tmp_path, path)
    finally:
        if tmp_path.exists():
            tmp_path.unlink(missing_ok=True)


def append_tfidf_rows(
    records: Sequence[ChunkRecord],
    *,
    vectorizer_path: Path,
    matrix_path: Path,
) -> int:
    if not records:
        return 0

    if not vectorizer_path.exists():
        raise FileNotFoundError(f"Missing TF-IDF vectorizer: {vectorizer_path}")
    if not matrix_path.exists():
        raise FileNotFoundError(f"Missing TF-IDF matrix: {matrix_path}")

    vectorizer = joblib.load(vectorizer_path)
    existing_matrix = joblib.load(matrix_path)
    if not sparse.issparse(existing_matrix):
        raise TypeError("Existing TF-IDF matrix is not a scipy sparse matrix.")

    texts = [record.text for record in records]
    new_matrix = vectorizer.transform(texts)

    combined = sparse.vstack([existing_matrix, new_matrix], format="csr")
    expected_rows = existing_matrix.shape[0] + new_matrix.shape[0]
    if combined.shape[0] != expected_rows:
        raise ValueError(
            f"Row count mismatch after append: expected {expected_rows}, got {combined.shape[0]}."
        )

    _write_atomic_joblib(combined, matrix_path)
    return new_matrix.shape[0]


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
        help="Directory holding TF-IDF artefacts.",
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
        print(f"No new TF-IDF rows to append. Skipped {skipped} existing chunk IDs.")
        return 0

    appended = append_tfidf_rows(
        collection.records,
        vectorizer_path=args.vector_store_dir / "tfidf_vectorizer.joblib",
        matrix_path=args.vector_store_dir / "tfidf_matrix.joblib",
    )

    doc_counts = ", ".join(
        f"{doc_id}={count}"
        for doc_id, count in sorted(collection.chunk_counts.items())
    )
    print(f"Appended {appended} TF-IDF rows ({doc_counts}).")
    if collection.skipped_existing:
        skipped = ", ".join(
            f"{doc_id}={count}" for doc_id, count in sorted(collection.skipped_existing.items())
        )
        print(f"Skipped existing chunk IDs already present: {skipped}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
