"""Enrich a doctags file with bibliographic metadata fetched from Crossref."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import List, Mapping, Sequence

import requests

BASE_DIR = Path(__file__).resolve().parents[1]
DOCLING_OUT = BASE_DIR / "data" / "docling_out"


def fetch_crossref_metadata(*, doi: str | None = None, title: str | None = None) -> Mapping[str, object] | None:
    session = requests.Session()
    session.headers["User-Agent"] = "LightRAG-Mineru-Fallback/1.0 (mailto:renebuttgen@example.com)"
    try:
        if doi:
            resp = session.get(f"https://api.crossref.org/works/{doi}", timeout=30)
            resp.raise_for_status()
            return resp.json().get("message", {})
        if title:
            resp = session.get(
                "https://api.crossref.org/works",
                params={"query.title": title, "rows": 1},
                timeout=30,
            )
            resp.raise_for_status()
            items = resp.json().get("message", {}).get("items") or []
            if items:
                return items[0]
    except requests.HTTPError as err:
        raise RuntimeError(f"Crossref request failed: {err}") from err
    except requests.RequestException as err:
        raise RuntimeError(f"Network error contacting Crossref: {err}") from err
    return None


def summarise_authors(authors: Sequence[Mapping[str, object]] | None) -> List[str]:
    result: List[str] = []
    if not authors:
        return result
    for idx, author in enumerate(authors, start=1):
        given = author.get("given") or ""
        family = author.get("family") or ""
        full = " ".join(part for part in [given, family] if part)
        if not full:
            continue
        result.append(f'<author order="{idx}">{full}</author>')
    return result


def extract_issued(data: Mapping[str, object]) -> str:
    issued = data.get("issued") or {}
    parts = issued.get("date-parts") if isinstance(issued, Mapping) else None
    if parts and isinstance(parts, list) and parts:
        primary = parts[0]
        if isinstance(primary, list) and primary:
            year = primary[0]
            rest = "-".join(str(x) for x in primary[1:])
            return f"{year}-{rest}" if rest else str(year)
    return ""


def build_doctags_lines(
    *,
    doc_id: str,
    doc_json: Mapping[str, object],
    metadata: Mapping[str, object] | None,
) -> List[str]:
    lines: List[str] = []
    lines.append(f"<docsource>MinerU fallback for {doc_id}</docsource>")

    if metadata:
        title = " ".join(metadata.get("title") or []) if metadata.get("title") else ""
        journal = " ".join(metadata.get("container-title") or []) if metadata.get("container-title") else ""
        doi = metadata.get("DOI") or ""
        publisher = metadata.get("publisher") or ""
        issued = extract_issued(metadata)
        volume = metadata.get("volume") or ""
        issue = metadata.get("issue") or ""
        page = metadata.get("page") or ""
        lines.append("<metadata>")
        if title:
            lines.append(f"  <title>{title}</title>")
        if doi:
            lines.append(f"  <doi>{doi}</doi>")
        if journal:
            lines.append(f"  <journal>{journal}</journal>")
        if publisher:
            lines.append(f"  <publisher>{publisher}</publisher>")
        if issued:
            lines.append(f"  <issued>{issued}</issued>")
        if volume or issue or page:
            lines.append("  <citation>")
            if volume:
                lines.append(f"    <volume>{volume}</volume>")
            if issue:
                lines.append(f"    <issue>{issue}</issue>")
            if page:
                lines.append(f"    <page>{page}</page>")
            lines.append("  </citation>")
        author_lines = summarise_authors(metadata.get("author"))
        if author_lines:
            lines.append("  <authors>")
            lines.extend(f"    {line}" for line in author_lines)
            lines.append("  </authors>")
        lines.append("</metadata>")

    texts = doc_json.get("texts") or []
    for item in texts:
        if not isinstance(item, Mapping):
            continue
        prov = item.get("prov") or []
        page_no = 1
        if isinstance(prov, list) and prov:
            prov0 = prov[0]
            if isinstance(prov0, Mapping):
                page_no = int(prov0.get("page_no") or page_no)
        text = (item.get("text") or "").strip()
        if not text:
            continue
        snippet = " ".join(text.split())
        lines.append(f"<text page=\"{page_no}\">{snippet}</text>")

    return lines


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("doc_id", help="Document identifier (folder name under data/docling_out/).")
    parser.add_argument(
        "--doi",
        help="DOI to fetch from Crossref. If omitted, title search is attempted.",
    )
    parser.add_argument(
        "--title",
        help="Optional title override for Crossref search.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Display enriched doctags without writing to disk.",
    )
    args = parser.parse_args()

    doc_dir = DOCLING_OUT / args.doc_id
    if not doc_dir.exists():
        raise SystemExit(f"Docling output directory not found: {doc_dir}")

    json_candidates = sorted(doc_dir.glob("*.json"))
    if not json_candidates:
        raise SystemExit(f"No JSON artefact found in {doc_dir}")
    json_path = json_candidates[0]
    doc_json = json.loads(json_path.read_text(encoding="utf-8"))

    title = args.title
    if not title:
        markdown_candidates = sorted(doc_dir.glob("*.md"))
        if markdown_candidates:
            first_line = markdown_candidates[0].read_text(encoding="utf-8").splitlines()[0].strip()
            if first_line:
                title = first_line

    metadata = fetch_crossref_metadata(doi=args.doi, title=title)
    lines = build_doctags_lines(doc_id=args.doc_id, doc_json=doc_json, metadata=metadata)

    if args.dry_run:
        print("\n".join(lines))
        return 0

    doctags_path = doc_dir / f"{args.doc_id}.doctags"
    doctags_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Updated {doctags_path} with enriched metadata.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

