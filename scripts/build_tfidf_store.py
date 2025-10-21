"""Build a local TF-IDF vector store from Docling ingestion batches."""
from __future__ import annotations

import json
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

ROOT_DIR = Path(__file__).resolve().parents[1]
STORE_DIR = ROOT_DIR / "lightRAG_store" / "vector_store"
CHUNK_METADATA_PATH = STORE_DIR / "chunk_metadata.jsonl"
TFIDF_MODEL_PATH = STORE_DIR / "tfidf_vectorizer.joblib"
TFIDF_MATRIX_PATH = STORE_DIR / "tfidf_matrix.joblib"
EMBEDDING_MATRIX_PATH = STORE_DIR / "embeddings.npy"
EMBEDDING_NORMS_PATH = STORE_DIR / "embedding_norms.npy"
EMBEDDING_STATE_PATH = STORE_DIR / "embedding_state.json"


def load_chunks(path: Path) -> List[dict]:
    chunks: List[dict] = []
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            record = json.loads(line)
            doc_id = record["doc_id"]
            source_path = record["source_path"]
            metadata = record.get("metadata", {})
            for chunk in record.get("chunks", []):
                chunks.append(
                    {
                        "doc_id": doc_id,
                        "source_path": source_path,
                        "metadata": metadata,
                        "chunk_id": chunk.get("chunk_id"),
                        "text": chunk.get("text", ""),
                        "label": chunk.get("label"),
                        "content_layer": chunk.get("content_layer"),
                        "provenance": chunk.get("provenance", []),
                    }
                )
    return chunks


def main() -> None:
    ingest_dir = ROOT_DIR / "lightRAG_store" / "ingest_batches"
    candidates = sorted(ingest_dir.glob("docling_batch_*.jsonl"))
    if not candidates:
        raise FileNotFoundError(f"No ingestion batches found in {ingest_dir}")
    batch_path = candidates[-1]

    STORE_DIR.mkdir(parents=True, exist_ok=True)

    chunks = load_chunks(batch_path)
    texts = [chunk["text"] for chunk in chunks]

    vectorizer = TfidfVectorizer(
        max_features=60000,
        stop_words="english",
        ngram_range=(1, 2),
        dtype="float32",
    )
    matrix = vectorizer.fit_transform(texts)

    joblib.dump(vectorizer, TFIDF_MODEL_PATH)
    joblib.dump(matrix, TFIDF_MATRIX_PATH)

    with CHUNK_METADATA_PATH.open("w", encoding="utf-8") as handle:
        for chunk in chunks:
            handle.write(json.dumps(chunk, ensure_ascii=False) + "\n")

    print(f"Indexed {len(chunks)} chunks. TF-IDF matrix shape: {matrix.shape}")

    embeddings = encode_retrieval(texts)
    np.save(EMBEDDING_MATRIX_PATH, embeddings)
    norms = np.linalg.norm(embeddings, axis=1).astype(np.float32)
    np.save(EMBEDDING_NORMS_PATH, norms)
    print(f"Stored embeddings with shape: {embeddings.shape}")


if __name__ == "__main__":
    main()
