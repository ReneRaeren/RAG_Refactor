"""Orchestrate incremental updates to the LightRAG vector store."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Iterable

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.update_chunk_metadata import append_chunk_metadata
from scripts.update_embeddings_incremental import append_embeddings
from scripts.update_tfidf_incremental import append_tfidf_rows
from scripts.vector_store_incremental_utils import collect_new_chunk_records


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
        help="Directory holding vector-store artefacts.",
    )
    parser.add_argument(
        "--manifest",
        type=Path,
        help="Optional path to record appended chunk IDs.",
    )
    parser.add_argument(
        "--batch-size",
        type=int,
        help="Override embedding batch size when encoding new chunks.",
    )
    parser.add_argument(
        "--skip-metadata",
        action="store_true",
        help="Do not append to chunk_metadata.jsonl.",
    )
    parser.add_argument(
        "--skip-tfidf",
        action="store_true",
        help="Do not append to the TF-IDF matrix.",
    )
    parser.add_argument(
        "--skip-embeddings",
        action="store_true",
        help="Do not append to embeddings.npy / embedding_norms.npy.",
    )
    parser.add_argument(
        "--no-backup",
        action="store_true",
        help="Skip creating chunk_metadata.jsonl.bak before appending.",
    )
    return parser.parse_args(argv)


def main(argv: Iterable[str] | None = None) -> int:
    args = parse_args(argv)
    vector_store_dir = args.vector_store_dir
    metadata_path = vector_store_dir / "chunk_metadata.jsonl"
    doc_metadata_path = vector_store_dir / "doc_bibliography_metadata.json"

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
        print(f"No updates to apply. Skipped {skipped} existing chunk IDs.")
        return 0

    doc_counts = ", ".join(
        f"{doc_id}={count}"
        for doc_id, count in sorted(collection.chunk_counts.items())
    )
    print(f"Preparing to append {len(collection.records)} chunks ({doc_counts}).")

    if not args.skip_metadata:
        summary = append_chunk_metadata(
            collection.records,
            metadata_path=metadata_path,
            backup=not args.no_backup,
            manifest_path=args.manifest,
        )
        print(f"chunk_metadata.jsonl: appended {summary.written} rows.")
        if summary.manifest_path:
            print(f"  Manifest written to {summary.manifest_path}")
    else:
        print("Skipping metadata append as requested.")

    if not args.skip_tfidf:
        appended = append_tfidf_rows(
            collection.records,
            vectorizer_path=vector_store_dir / "tfidf_vectorizer.joblib",
            matrix_path=vector_store_dir / "tfidf_matrix.joblib",
        )
        print(f"tfidf_matrix.joblib: appended {appended} rows.")
    else:
        print("Skipping TF-IDF append as requested.")

    if not args.skip_embeddings:
        appended = append_embeddings(
            collection.records,
            embeddings_path=vector_store_dir / "embeddings.npy",
            norms_path=vector_store_dir / "embedding_norms.npy",
            batch_size=args.batch_size,
        )
        print(f"embeddings.npy / embedding_norms.npy: appended {appended} rows.")
    else:
        print("Skipping embeddings append as requested.")

    if collection.skipped_existing:
        skipped = ", ".join(
            f"{doc_id}={count}" for doc_id, count in sorted(collection.skipped_existing.items())
        )
        print(f"Skipped existing chunk IDs already present: {skipped}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

