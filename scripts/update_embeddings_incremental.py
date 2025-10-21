"""Append retrieval embeddings for newly ingested LightRAG chunks."""
from __future__ import annotations

import argparse
import os
import sys
import tempfile
from pathlib import Path
from typing import Iterable, Sequence

import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.local_models import encode_retrieval
from scripts.vector_store_incremental_utils import (
    ChunkRecord,
    collect_new_chunk_records,
)


def _load_existing_array(path: Path, *, expected_ndim: int) -> np.ndarray:
    if not path.exists():
        raise FileNotFoundError(f"Missing embeddings artefact: {path}")
    array = np.load(path, allow_pickle=False)
    if array.ndim != expected_ndim:
        raise ValueError(
            f"Expected a {expected_ndim}D array at {path}, got shape {array.shape}"
        )
    return array


def _write_atomic_npy(array: np.ndarray, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=path.parent, suffix=".tmp.npy")
    tmp_path = Path(tmp_name)
    os.close(fd)
    try:
        with tmp_path.open("wb") as handle:
            np.save(handle, array)
        os.replace(tmp_path, path)
    finally:
        if tmp_path.exists():
            tmp_path.unlink(missing_ok=True)


def append_embeddings(
    records: Sequence[ChunkRecord],
    *,
    embeddings_path: Path,
    norms_path: Path,
    batch_size: int | None = None,
) -> int:
    if not records:
        return 0

    existing_embeddings = _load_existing_array(embeddings_path, expected_ndim=2)
    existing_norms = _load_existing_array(norms_path, expected_ndim=1)
    if existing_embeddings.shape[0] != existing_norms.shape[0]:
        raise ValueError(
            "Embedding and norm arrays have mismatched row counts "
            f"({existing_embeddings.shape[0]} vs {existing_norms.shape[0]})."
        )

    texts = [record.text for record in records]
    new_embeddings = encode_retrieval(texts, batch_size=batch_size)
    if new_embeddings.ndim != 2:
        raise ValueError(f"Expected 2D embeddings, got shape {new_embeddings.shape}")
    new_embeddings = new_embeddings.astype(np.float32, copy=False)

    combined_embeddings = np.concatenate([existing_embeddings, new_embeddings], axis=0)

    new_norms = np.linalg.norm(new_embeddings, axis=1).astype(np.float32, copy=False)
    combined_norms = np.concatenate([existing_norms, new_norms], axis=0)
    if combined_embeddings.shape[0] != combined_norms.shape[0]:
        raise ValueError(
            "Combined embeddings and norms are misaligned after append."
        )

    _write_atomic_npy(combined_embeddings, embeddings_path)
    _write_atomic_npy(combined_norms, norms_path)
    return new_embeddings.shape[0]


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
        help="Directory holding embedding artefacts.",
    )
    parser.add_argument(
        "--batch-size",
        type=int,
        help="Override embedding batch size when encoding new chunks.",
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
        print(f"No new embeddings to append. Skipped {skipped} existing chunk IDs.")
        return 0

    appended = append_embeddings(
        collection.records,
        embeddings_path=args.vector_store_dir / "embeddings.npy",
        norms_path=args.vector_store_dir / "embedding_norms.npy",
        batch_size=args.batch_size,
    )

    doc_counts = ", ".join(
        f"{doc_id}={count}"
        for doc_id, count in sorted(collection.chunk_counts.items())
    )
    print(f"Appended {appended} embeddings ({doc_counts}).")
    if collection.skipped_existing:
        skipped = ", ".join(
            f"{doc_id}={count}" for doc_id, count in sorted(collection.skipped_existing.items())
        )
        print(f"Skipped existing chunk IDs already present: {skipped}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
