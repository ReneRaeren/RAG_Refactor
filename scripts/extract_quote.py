"""Extracts exact quotations from Docling JSON outputs with provenance metadata."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional

ROOT_DIR = Path(__file__).resolve().parents[1]
DOCLING_OUTPUT_DIR = ROOT_DIR / "data" / "docling_out"


def load_docling_json(doc_id: str) -> Dict[str, Any]:
    doc_dir = DOCLING_OUTPUT_DIR / doc_id / "json"
    if not doc_dir.exists():
        raise FileNotFoundError(f"Docling JSON directory missing for {doc_id}: {doc_dir}")

    json_files = sorted(doc_dir.glob("*.json"))
    if not json_files:
        raise FileNotFoundError(f"No JSON files found for {doc_id} under {doc_dir}")

    content = json.loads(json_files[0].read_text(encoding="utf-8"))
    return content


def walk_nodes(node: Any) -> Iterable[Dict[str, Any]]:
    if isinstance(node, dict):
        if "text" in node:
            yield node
        for value in node.values():
            yield from walk_nodes(value)
    elif isinstance(node, list):
        for item in node:
            yield from walk_nodes(item)


def match_nodes(nodes: Iterable[Dict[str, Any]], query: str) -> List[Dict[str, Any]]:
    matches: List[Dict[str, Any]] = []
    lower_query = query.lower()
    for node in nodes:
        text = str(node.get("text", ""))
        if lower_query in text.lower():
            matches.append(node)
    return matches


def extract_provenance(node: Dict[str, Any]) -> Dict[str, Any]:
    coordinates = node.get("coordinates") or node.get("bbox")
    page = node.get("page") or node.get("page_number")
    block_type = node.get("type") or node.get("category")
    return {
        "text": node.get("text", ""),
        "page": page,
        "coordinates": coordinates,
        "type": block_type,
        "raw": node,
    }


def extract_quote(doc_id: str, query: str, limit: int = 5) -> List[Dict[str, Any]]:
    data = load_docling_json(doc_id)
    nodes = walk_nodes(data)
    matches = match_nodes(nodes, query)[:limit]
    return [extract_provenance(node) for node in matches]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Locate quotes in Docling JSON outputs")
    parser.add_argument("doc_id", help="Docling output folder name (PDF stem)")
    parser.add_argument("query", help="Substring to search for")
    parser.add_argument("--limit", type=int, default=5, help="Maximum number of matches to return")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    results = extract_quote(args.doc_id, args.query, args.limit)
    print(json.dumps({"doc_id": args.doc_id, "query": args.query, "results": results}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
