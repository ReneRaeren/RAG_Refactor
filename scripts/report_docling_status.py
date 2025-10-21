"""Summarize Docling parse coverage per SAF folder."""
from __future__ import annotations

import csv
from collections import Counter, defaultdict
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT_DIR / "data" / "pdf_manifest.csv"


def main() -> None:
    if not MANIFEST_PATH.exists():
        raise FileNotFoundError(f"Manifest not found: {MANIFEST_PATH}")

    per_folder: dict[str, Counter[str]] = defaultdict(Counter)
    total = Counter()

    with MANIFEST_PATH.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            folder = row.get("folder", "unknown")
            status = row.get("status", "unknown") or "unknown"
            per_folder[folder][status] += 1
            total[status] += 1

    print("Overall status counts:")
    for status, count in total.most_common():
        print(f"  {status}: {count}")

    print("\nPer-folder status breakdown:")
    for folder in sorted(per_folder):
        counts = per_folder[folder]
        total_docs = sum(counts.values())
        statuses = ", ".join(f"{status}={count}" for status, count in counts.most_common())
        print(f"- {folder} ({total_docs} docs): {statuses}")


if __name__ == "__main__":
    main()
