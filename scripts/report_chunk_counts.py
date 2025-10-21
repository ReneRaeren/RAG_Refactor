"""Estimate chunk counts per document based on LightRAG defaults."""
from __future__ import annotations

import argparse
import math
from collections import Counter
from pathlib import Path
from typing import Dict

try:
    import tiktoken
except ImportError as exc:  # pragma: no cover - utility script
    raise SystemExit(
        "tiktoken is required for this script. Install with `pip install tiktoken`."
    ) from exc


def iter_markdown_docs(root: Path) -> Dict[str, Path]:
    docs: Dict[str, Path] = {}
    for md_path in sorted(root.glob("*/**/*.md")):
        doc_id = md_path.stem
        docs[doc_id] = md_path
    return docs


def count_chunks_for_tokens(token_count: int, chunk_size: int, overlap: int) -> int:
    if token_count <= 0:
        return 0
    step = max(1, chunk_size - overlap)
    # Mirror the range(0, token_count, step) logic used in chunking_by_token_size
    return len(range(0, token_count, step))


def main() -> None:
    parser = argparse.ArgumentParser(description="Report chunk counts per markdown document.")
    parser.add_argument(
        "--doc-root",
        type=Path,
        default=Path("data/docling_out"),
        help="Root directory containing markdown documents.",
    )
    parser.add_argument(
        "--chunk-size",
        type=int,
        default=1200,
        help="Maximum tokens per chunk (LightRAG default: 1200).",
    )
    parser.add_argument(
        "--chunk-overlap",
        type=int,
        default=100,
        help="Token overlap between chunks (LightRAG default: 100).",
    )
    parser.add_argument(
        "--encoding",
        type=str,
        default="gpt-4o-mini",
        help="Tiktoken model encoding (default: gpt-4o-mini).",
    )
    parser.add_argument(
        "--top",
        type=int,
        default=None,
        help="Show only the top N documents by chunk count.",
    )
    args = parser.parse_args()

    docs = iter_markdown_docs(args.doc_root)
    if not docs:
        print(f"No markdown documents found under {args.doc_root}")
        return

    try:
        encoding = tiktoken.encoding_for_model(args.encoding)
    except KeyError:
        # Fallback to base encoding
        encoding = tiktoken.get_encoding("cl100k_base")

    chunk_counts = Counter()
    token_counts = Counter()

    for doc_id, md_path in docs.items():
        text = md_path.read_text(encoding="utf-8")
        tokens = encoding.encode(text)
        token_count = len(tokens)
        chunk_count = count_chunks_for_tokens(token_count, args.chunk_size, args.chunk_overlap)
        token_counts[doc_id] = token_count
        chunk_counts[doc_id] = chunk_count

    total_docs = len(chunk_counts)
    total_chunks = sum(chunk_counts.values())
    total_tokens = sum(token_counts.values())

    print(f"Total documents: {total_docs}")
    print(f"Total tokens:    {total_tokens:,}")
    print(f"Total chunks:    {total_chunks:,}")
    print()
    print("Chunks per document:")

    items = chunk_counts.most_common(args.top)
    for doc_id, count in items:
        tokens = token_counts[doc_id]
        estimated_calls = count  # one extraction per chunk
        print(f"{doc_id}: {count} chunks (~{tokens} tokens, {estimated_calls} calls)")


if __name__ == "__main__":
    main()
