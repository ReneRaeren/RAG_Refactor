"""Preprocess Docling markdown files into structured sections for adaptive chunking."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Iterator, List, Optional


SKIP_SECTIONS = {
    "acknowledgements",
    "acknowledgment",
    "funding",
    "author contributions",
    "conflict of interest",
    "competing interests",
}

BIG_CHUNK_SECTIONS = {
    "introduction",
}

DETAIL_SECTIONS = {
    "abstract",
    "methods",
    "methodology",
    "materials and methods",
    "results",
    "discussion",
    "conclusion",
    "conclusions",
    "findings",
}

REFERENCES_KEYWORDS = {"references", "bibliography"}
APPENDIX_KEYWORDS = {"appendix", "supplementary", "supplemental"}


UPPER_HEADING_RE = re.compile(r"^[A-Z0-9\s\-:,()]{3,}$")
DOTTED_LEADER_RE = re.compile(r"\.{3,}\s*$")


def iter_markdown_files(root: Path) -> Iterator[tuple[str, Path]]:
    for md_path in sorted(root.glob("*/**/*.md")):
        doc_id = md_path.stem
        yield doc_id, md_path


def normalise_heading(raw: str) -> str:
    return re.sub(r"\s+", " ", raw.strip()).strip(" .:-").lower()


def detect_tag(heading: str) -> Optional[str]:
    lowered = heading

    for keyword in REFERENCES_KEYWORDS | APPENDIX_KEYWORDS:
        if keyword in lowered:
            return "skip"

    for keyword in SKIP_SECTIONS:
        if keyword in lowered:
            return "skip"

    for keyword in BIG_CHUNK_SECTIONS:
        if keyword in lowered:
            return "big_chunk"

    for keyword in DETAIL_SECTIONS:
        if keyword in lowered:
            return "detail"

    return "detail"  # default


def is_heading(line: str) -> Optional[str]:
    stripped = line.strip()
    if not stripped:
        return None

    if stripped.startswith("#"):
        return stripped.lstrip("#").strip()

    if UPPER_HEADING_RE.match(stripped):
        return stripped.title()

    if DOTTED_LEADER_RE.search(stripped):
        return stripped.rstrip(".").strip().title()

    if stripped.endswith(":") and len(stripped) <= 60:
        words = stripped[:-1].split()
        if words and all(word[0].isupper() for word in words if word):
            return stripped[:-1]

    return None


def clean_line(line: str) -> Optional[str]:
    stripped = line.strip()
    if not stripped:
        return None

    # remove figure/table captions
    if stripped.lower().startswith(("figure ", "fig. ", "table ")):
        return None

    # Remove lines that are mostly numbers (likely page numbers / footers)
    if len(re.sub(r"\d", "", stripped)) < 5:
        return None

    return stripped


def preprocess_file(doc_id: str, md_path: Path) -> dict:
    sections: List[dict] = []
    current_heading = "untitled"
    current_tag = "detail"
    buffer: List[str] = []

    def flush() -> None:
        text = "\n".join(buffer).strip()
        if not text:
            return
        sections.append(
            {
                "heading": current_heading,
                "tag": current_tag,
                "text": text,
            }
        )

    for raw_line in md_path.read_text(encoding="utf-8", errors="ignore").splitlines():
        heading_candidate = is_heading(raw_line)
        if heading_candidate is not None:
            flush()
            buffer.clear()
            current_heading = heading_candidate.strip()
            current_tag = detect_tag(normalise_heading(current_heading))
            continue

        cleaned = clean_line(raw_line)
        if cleaned is not None:
            buffer.append(cleaned)

    flush()

    # Filter out skip sections
    filtered_sections = [
        section for section in sections if section["tag"] != "skip" and section["text"]
    ]

    return {
        "doc_id": doc_id,
        "source_path": str(md_path),
        "sections": filtered_sections,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Preprocess markdown documents into structured sections."
    )
    parser.add_argument(
        "--doc-root",
        type=Path,
        default=Path("data/docling_out"),
        help="Root directory containing markdown documents.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("derived_docs"),
        help="Directory to store section JSON files.",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=None,
        help="Process only the first N documents (for testing).",
    )
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)

    processed = 0
    for doc_id, md_path in iter_markdown_files(args.doc_root):
        if args.limit is not None and processed >= args.limit:
            break
        data = preprocess_file(doc_id, md_path)
        output_path = args.output_dir / f"{doc_id}.json"
        output_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        processed += 1

    print(f"Processed {processed} documents into {args.output_dir}")


if __name__ == "__main__":
    main()
