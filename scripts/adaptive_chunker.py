"""Generate adaptive chunk definitions from scored sections."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Iterable, List, Tuple

import tiktoken
import math


DEFAULT_ENCODING = "gpt-4o-mini"


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def jaccard_similarity(tail: List[int], head: List[int]) -> float:
    if not tail or not head:
        return 0.0
    set_tail = set(tail)
    set_head = set(head)
    intersection = len(set_tail & set_head)
    union = len(set_tail | set_head)
    if union == 0:
        return 0.0
    return intersection / union


def chunk_text(
    text: str,
    encoding,
    max_tokens: int,
    overlap: int,
) -> List[str]:
    tokens = encoding.encode(text)
    if not tokens:
        return []

    max_tokens = max(max_tokens, 1)
    overlap = max(overlap, 0)
    chunks: List[str] = []
    start = 0
    length = len(tokens)

    while start < length:
        end = min(start + max_tokens, length)
        chunk_tokens = tokens[start:end]
        if not chunk_tokens:
            break
        chunk_text_str = encoding.decode(chunk_tokens).strip()
        if chunk_text_str:
            chunks.append(chunk_text_str)

        if end >= length:
            break

        if overlap <= 0:
            start = end
            continue

        tail_window = chunk_tokens[-min(overlap, len(chunk_tokens)) :]
        head_window = tokens[end : min(end + overlap, length)]
        similarity = jaccard_similarity(tail_window, head_window)

        if similarity < 0.1 and head_window:
            start = max(end - overlap, start + 1)
        else:
            start = end

    return chunks


def make_chunk_id(doc_id: str, order: int, content: str) -> str:
    digest = hashlib.md5(f"{doc_id}-{order}-{content[:32]}".encode("utf-8")).hexdigest()
    return f"chunk-{digest}"


def process_document(
    doc_id: str,
    derived: dict,
    scored: dict,
    encoding,
    detail_chunk_size: int,
    detail_overlap: int,
    big_chunk_size: int,
) -> dict:
    derived_sections = derived.get("sections", [])
    scored_sections = scored.get("sections", [])

    if len(derived_sections) != len(scored_sections):
        raise ValueError(
            f"Section count mismatch for {doc_id}: derived={len(derived_sections)} "
            f"scored={len(scored_sections)}"
        )

    chunks = []
    order = 0
    tokens_before = 0
    chunks_estimated_before = 0
    tokens_after = 0

    for idx, (base_section, scored_section) in enumerate(zip(derived_sections, scored_sections)):
        full_text = base_section.get("text", "").strip()
        tag = base_section.get("tag", "detail")
        heading = base_section.get("heading", f"section-{idx}")

        section_tokens = len(encoding.encode(full_text))
        tokens_before += section_tokens

        if tag == "big_chunk":
            base_size = big_chunk_size
        elif tag == "references":
            base_size = max(big_chunk_size, detail_chunk_size)
        else:
            base_size = detail_chunk_size
        chunks_estimated_before += max(1, math.ceil(section_tokens / max(base_size, 1)))

        if not full_text:
            continue

        if tag == "references":
            # Single chunk for references / appendices
            selected_texts = [full_text]
            max_tokens = big_chunk_size
            overlap = 0
        else:
            kept_paragraphs = [
                paragraph["text"]
                for paragraph in scored_section.get("paragraphs", [])
                if paragraph.get("keep")
            ]
            if not kept_paragraphs:
                # Fallback to highest scoring paragraph or whole text
                all_paragraphs = [p["text"] for p in scored_section.get("paragraphs", [])]
                if all_paragraphs:
                    kept_paragraphs = [all_paragraphs[0]]
                else:
                    kept_paragraphs = [full_text]

            joined_text = "\n\n".join(kept_paragraphs).strip()
            if tag == "big_chunk":
                selected_texts = [joined_text]
                max_tokens = big_chunk_size
                overlap = 0
            else:
                selected_texts = [joined_text]
                max_tokens = detail_chunk_size
                overlap = detail_overlap

        # Generate chunks for the selected text(s)
        for text_piece in selected_texts:
            split_chunks = chunk_text(text_piece, encoding, max_tokens=max_tokens, overlap=overlap)
            if not split_chunks:
                continue
            for chunk_text_content in split_chunks:
                order += 1
                token_len = len(encoding.encode(chunk_text_content))
                tokens_after += token_len
                chunks.append(
                    {
                        "chunk_id": make_chunk_id(doc_id, order, chunk_text_content),
                        "content": chunk_text_content,
                        "section_heading": heading,
                        "section_tag": tag,
                        "token_count": token_len,
                        "order": order,
                    }
                )

    stats = {
        "tokens_before": tokens_before,
        "tokens_after": tokens_after,
        "chunks_estimated_before": chunks_estimated_before,
        "chunks_after": len(chunks),
    }

    return {
        "doc_id": doc_id,
        "chunks": chunks,
        "stats": stats,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate adaptive chunk definitions.")
    parser.add_argument(
        "--derived-dir",
        type=Path,
        default=Path("derived_docs"),
        help="Directory containing preprocessed section JSON files.",
    )
    parser.add_argument(
        "--scored-dir",
        type=Path,
        default=Path("scored_docs"),
        help="Directory containing TF-IDF scored section JSON files.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("adaptive_chunks"),
        help="Directory to store adaptive chunk JSON files.",
    )
    parser.add_argument(
        "--encoding",
        type=str,
        default=DEFAULT_ENCODING,
        help="Tokenizer encoding model to use (default: gpt-4o-mini).",
    )
    parser.add_argument(
        "--detail-chunk-size",
        type=int,
        default=1600,
        help="Token cap for detail sections (default: 1600).",
    )
    parser.add_argument(
        "--detail-overlap",
        type=int,
        default=20,
        help="Token overlap for detail sections (default: 20).",
    )
    parser.add_argument(
        "--big-chunk-size",
        type=int,
        default=3000,
        help="Token cap for big narrative sections (default: 3000).",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=None,
        help="Process only the first N documents (for testing).",
    )
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)
    encoding = tiktoken.encoding_for_model(args.encoding)

    processed = 0
    for derived_path in sorted(args.derived_dir.glob("*.json")):
        if args.limit is not None and processed >= args.limit:
            break

        doc_id = derived_path.stem
        scored_path = args.scored_dir / f"{doc_id}.json"
        if not scored_path.exists():
            print(f"[WARN] No scored data for {doc_id}, skipping.")
            continue

        derived_data = load_json(derived_path)
        scored_data = load_json(scored_path)

        adaptive = process_document(
            doc_id,
            derived=derived_data,
            scored=scored_data,
            encoding=encoding,
            detail_chunk_size=args.detail_chunk_size,
            detail_overlap=args.detail_overlap,
            big_chunk_size=args.big_chunk_size,
        )

        output_path = args.output_dir / f"{doc_id}.json"
        output_path.write_text(json.dumps(adaptive, ensure_ascii=False, indent=2), encoding="utf-8")
        processed += 1

    print(
        f"Generated adaptive chunks for {processed} documents into {args.output_dir} "
        f"(detail={args.detail_chunk_size}/{args.detail_overlap}, big={args.big_chunk_size})"
    )


if __name__ == "__main__":
    main()
