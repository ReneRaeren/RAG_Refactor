"""Generate or update data/pdf_manifest.csv by scanning SAF research folders."""
from __future__ import annotations

import argparse
import csv
import hashlib
from datetime import datetime
from pathlib import Path
from typing import Iterable, List

from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parents[1]
DEFAULT_SOURCE_ROOT = ROOT_DIR.parent / "research"
MANIFEST_PATH = ROOT_DIR / "data" / "pdf_manifest.csv"

SAF_PREFIXES = (
    "1_SAF_from_algae_",
    "1_saf_from_algae",
)

CSV_HEADERS = [
    "folder",
    "relative_path",
    "doi",
    "title",
    "last_modified",
    "status",
]


EXCLUDED_PARTS = {"mineru_output"}


def iter_pdfs(source_root: Path) -> Iterable[Path]:
    for path in source_root.rglob("*.pdf"):
        if not path.is_file():
            continue
        if any(part in EXCLUDED_PARTS for part in path.parts):
            continue
        yield path


def folder_label(path: Path, source_root: Path) -> str:
    parts = path.relative_to(source_root).parts
    if not parts:
        return ""
    return parts[0]


def to_manifest_row(path: Path, source_root: Path) -> List[str]:
    rel_path = path.relative_to(source_root).as_posix()
    folder = folder_label(path, source_root)
    last_modified = datetime.fromtimestamp(path.stat().st_mtime).isoformat()
    status = "pending"
    return [folder, rel_path, "", "", last_modified, status]


def write_manifest(rows: List[List[str]]) -> None:
    MANIFEST_PATH.parent.mkdir(parents=True, exist_ok=True)
    with MANIFEST_PATH.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(CSV_HEADERS)
        writer.writerows(rows)


def is_target_folder(folder_name: str) -> bool:
    if not folder_name:
        return False
    return folder_name.startswith(SAF_PREFIXES)


def filter_rows(rows: Iterable[List[str]]) -> List[List[str]]:
    filtered: List[List[str]] = []
    seen_hashes: set[str] = set()
    for row in rows:
        folder = row[0]
        if not is_target_folder(folder):
            continue
        fingerprint = hashlib.sha1("::".join(row).encode("utf-8")).hexdigest()
        if fingerprint in seen_hashes:
            continue
        seen_hashes.add(fingerprint)
        filtered.append(row)
    return sorted(filtered, key=lambda r: r[1])


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build pdf_manifest.csv from research folders")
    parser.add_argument(
        "--source-root",
        type=Path,
        default=DEFAULT_SOURCE_ROOT,
        help="Override the input directory (defaults to ../research)",
    )
    return parser.parse_args()


def main() -> None:
    load_dotenv()
    args = parse_args()
    source_root = args.source_root
    if not source_root.exists():
        raise FileNotFoundError(f"Source root not found: {source_root}")

    rows = [to_manifest_row(path, source_root) for path in iter_pdfs(source_root)]
    if not rows:
        raise SystemExit("No PDFs found; manifest not updated.")

    filtered_rows = filter_rows(rows)
    write_manifest(filtered_rows)
    print(f"Wrote {len(filtered_rows)} entries to {MANIFEST_PATH}")


if __name__ == "__main__":
    main()
