"""Update data/pdf_manifest.csv with Docling parse status."""
from __future__ import annotations

import csv
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT_DIR / "data" / "pdf_manifest.csv"
DOCLING_OUTPUT_DIR = ROOT_DIR / "data" / "docling_out"


def detect_status(doc_stem: str) -> str:
    doc_dir = DOCLING_OUTPUT_DIR / doc_stem
    if not doc_dir.exists():
        return "missing_output"
    json_file = doc_dir / f"{doc_stem}.json"
    md_file = doc_dir / f"{doc_stem}.md"
    doctags_file = doc_dir / f"{doc_stem}.doctags"
    if all(path.exists() for path in (json_file, md_file, doctags_file)):
        return "parsed"
    return "partial_output"


def main() -> None:
    if not MANIFEST_PATH.exists():
        raise FileNotFoundError(f"Manifest not found: {MANIFEST_PATH}")

    with MANIFEST_PATH.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))

    for row in rows:
        relative = row.get("relative_path", "").strip()
        if not relative:
            continue
        doc_stem = Path(relative).name.rsplit(".", 1)[0]
        row["status"] = detect_status(doc_stem)

    with MANIFEST_PATH.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
