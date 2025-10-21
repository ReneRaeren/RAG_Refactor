"""Build a lightweight TF-IDF + embedding store from a LightRAG working directory."""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import List

import joblib
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.local_models import encode_retrieval


def load_chunks(work_dir: Path) -> List[dict]:
    text_chunk_path = work_dir / "kv_store_text_chunks.json"
    if not text_chunk_path.exists():
        raise FileNotFoundError(f"Missing text chunk store: {text_chunk_path}")

    chunk_store = json.loads(text_chunk_path.read_text())

    doc_status_path = work_dir / "kv_store_doc_status.json"
    doc_status = (
        json.loads(doc_status_path.read_text()) if doc_status_path.exists() else {}
    )
    doc_paths = {
        doc_id: status.get("file_path", "")
        for doc_id, status in doc_status.items()
    }

    chunks: List[dict] = []
    for chunk_id, payload in chunk_store.items():
        doc_id = payload.get("doc_id") or payload.get("full_doc_id", "unknown_doc")
        text = payload.get("content", "")
        file_path = doc_paths.get(doc_id, "")
        folder = Path(file_path).parent.name if file_path else ""

        chunks.append(
            {
                "chunk_id": chunk_id,
                "doc_id": doc_id,
                "text": text,
                "metadata": {"folder": folder, "file_path": file_path},
                "provenance": [],
            }
        )

    return chunks


def write_metadata(chunks: List[dict], output_dir: Path) -> None:
    metadata_path = output_dir / "chunk_metadata.jsonl"
    with metadata_path.open("w", encoding="utf-8") as handle:
        for chunk in chunks:
            handle.write(json.dumps(chunk, ensure_ascii=False) + "\n")


def build_tfidf(chunks: List[dict], output_dir: Path) -> None:
    texts = [chunk["text"] for chunk in chunks]
    vectorizer = TfidfVectorizer(
        max_features=60000,
        stop_words="english",
        dtype="float32",
    )
    matrix = vectorizer.fit_transform(texts)

    joblib.dump(vectorizer, output_dir / "tfidf_vectorizer.joblib")
    joblib.dump(matrix, output_dir / "tfidf_matrix.joblib")


def build_embeddings(chunks: List[dict], output_dir: Path) -> None:
    texts = [chunk["text"] for chunk in chunks]
    total = len(texts)
    if total == 0:
        empty = np.zeros((0, 0), dtype=np.float32)
        np.save(output_dir / "embeddings.npy", empty)
        np.save(output_dir / "embedding_norms.npy", empty)
        return

    batch_size = int(os.getenv("VECTOR_STORE_EMBED_BATCH", "256"))
    batch_size = max(1, batch_size)

    batches: List[np.ndarray] = []
    for start in range(0, total, batch_size):
        end = min(start + batch_size, total)
        batch_texts = texts[start:end]
        batch_embeddings = encode_retrieval(batch_texts)
        batches.append(batch_embeddings)

        completed = end
        percent = (completed / total) * 100
        print(
            f"  Embeddings: {completed}/{total} ({percent:5.1f}%)",
            flush=True,
        )

    embeddings = np.vstack(batches)
    np.save(output_dir / "embeddings.npy", embeddings)
    norms = np.linalg.norm(embeddings, axis=1).astype(np.float32)
    np.save(output_dir / "embedding_norms.npy", norms)


def main() -> None:
    parser = argparse.ArgumentParser(description="Build a small vector store for testing.")
    parser.add_argument(
        "--working-dir",
        type=Path,
        default=Path("rag_storage"),
        help="LightRAG working directory containing kv_store_text_chunks.json",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("lightRAG_store/vector_store"),
        help="Directory to write vector store artefacts.",
    )
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)

    print(f"Loading chunks from {args.working_dir} ...")
    chunks = load_chunks(args.working_dir)
    print(f"Loaded {len(chunks)} chunks")

    print("Writing metadata JSONL ...")
    write_metadata(chunks, args.output_dir)

    print("Building TF-IDF matrix ...")
    build_tfidf(chunks, args.output_dir)
    print("TF-IDF vectorizer and matrix saved.")

    print("Generating embeddings with local retrieval model ...")
    build_embeddings(chunks, args.output_dir)
    print("Vector store build complete.")


if __name__ == "__main__":
    main()
