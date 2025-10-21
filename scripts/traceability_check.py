"""Validates that generated answers include provenance metadata for traceability."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, Iterable, List

REQUIRED_FIELDS = {"doc_id", "folder", "page", "coordinates", "quote"}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Ensure each answer contains provenance entries with required fields."
    )
    parser.add_argument(
        "input",
        help="Path to a JSON or JSONL file containing responses with provenance metadata.",
    )
    return parser.parse_args()


def load_records(path: Path) -> Iterable[Dict[str, Any]]:
    text = path.read_text(encoding="utf-8")
    try:
        data = json.loads(text)
        if isinstance(data, list):
            yield from data
        elif isinstance(data, dict):
            yield data
        else:
            raise ValueError("Unsupported JSON structure: expected dict or list")
    except json.JSONDecodeError:
        for line in text.splitlines():
            line = line.strip()
            if not line:
                continue
            yield json.loads(line)


def validate_provenance(entry: Dict[str, Any]) -> List[str]:
    errors: List[str] = []
    provenance = entry.get("provenance")
    if not provenance:
        errors.append("missing provenance block")
        return errors

    for index, item in enumerate(provenance):
        missing = REQUIRED_FIELDS - set(item.keys())
        if missing:
            errors.append(f"item {index} missing fields: {', '.join(sorted(missing))}")
    return errors


def main() -> None:
    args = parse_args()
    path = Path(args.input)
    if not path.exists():
        raise FileNotFoundError(f"Input file not found: {path}")

    failures = 0
    for idx, record in enumerate(load_records(path)):
        problems = validate_provenance(record)
        if problems:
            failures += 1
            print(f"Entry {idx}: FAILED")
            for problem in problems:
                print(f"  - {problem}")
    if failures == 0:
        print("All entries contain the required provenance metadata.")
    else:
        print(f"Traceability check completed with {failures} failures.")


if __name__ == "__main__":
    main()
