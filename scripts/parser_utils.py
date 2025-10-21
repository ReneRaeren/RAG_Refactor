"""Helpers for converting PDFs into Docling-compatible artefacts."""
from __future__ import annotations

import json
import shutil
import subprocess
import tempfile
import sys
from dataclasses import dataclass
from html import escape
from pathlib import Path
from typing import Iterable, List, Mapping, Sequence


DOC_OUTPUT_NAMES = (".json", ".md", ".doctags")


@dataclass(slots=True)
class ParseResult:
    parser: str
    output_dir: Path
    artifacts: Mapping[str, Path]


class ParseError(RuntimeError):
    """Raised when a parser fails."""


def _resolve_cli(executable: str) -> str:
    from shutil import which

    path = which(executable)
    if path:
        return path

    # Fall back to sibling of current Python executable (useful inside venv)
    alt_path = Path(sys.executable).with_name(executable)
    if alt_path.exists():
        return str(alt_path)
    raise ParseError(f"{executable} CLI not found in PATH")


def _rename_artifacts(source_dir: Path, doc_id: str) -> dict[str, Path]:
    """Rename the first matching artefacts in *source_dir* to <doc_id>.*."""

    renamed: dict[str, Path] = {}
    source_dir.mkdir(parents=True, exist_ok=True)
    for suffix in DOC_OUTPUT_NAMES:
        target_name = f"{doc_id}{suffix}"
        target_path = source_dir / target_name
        if target_path.exists():
            renamed[suffix] = target_path
            continue

        matches = sorted(source_dir.glob(f"*{suffix}"))
        if not matches:
            raise ParseError(f"Expected {suffix} artefact missing in {source_dir}")

        src = matches[0]
        shutil.move(str(src), str(target_path))
        renamed[suffix] = target_path

    return renamed


def run_docling(
    pdf_path: Path,
    output_dir: Path,
    *,
    doc_id: str,
    timeout: int = 600,
    extra_args: Sequence[str] | None = None,
) -> ParseResult:
    """Invoke the Docling CLI and normalise artefact filenames."""

    docling_cli = _resolve_cli("docling")

    cmd = [
        docling_cli,
        "--to",
        "json",
        "--to",
        "md",
        "--to",
        "doctags",
        "--no-ocr",
        "--output",
        str(output_dir),
        str(pdf_path),
    ]
    if extra_args:
        cmd[1:1] = list(extra_args)

    try:
        completed = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
    except FileNotFoundError as exc:  # pragma: no cover - environment guard
        raise ParseError("docling CLI not found in PATH") from exc
    except subprocess.TimeoutExpired as exc:
        raise ParseError(f"Docling timed out after {timeout}s") from exc

    if completed.returncode != 0:
        raise ParseError(f"Docling failed ({completed.returncode}): {completed.stderr.strip()}")

    artifacts = _rename_artifacts(output_dir, doc_id)
    return ParseResult(parser="docling", output_dir=output_dir, artifacts=artifacts)


def _ensure_mineru_cli() -> str:
    try:
        return _resolve_cli("mineru")
    except ParseError as exc:
        raise ParseError(
            "mineru CLI not found. Install MinerU 2.0 (`pip install 'mineru[core]'`)."
        ) from exc


def _int_or_default(value: object, default: int) -> int:
    try:
        return int(value)  # type: ignore[call-arg]
    except Exception:
        return default


def _coerce_text(item: Mapping[str, object]) -> str:
    content_type = str(item.get("type") or "text").lower()
    if content_type == "text":
        text = item.get("text") or ""
    elif content_type == "table":
        segments: List[str] = []
        for key in ("table_caption", "table_body", "table_footnote"):
            value = item.get(key)
            if isinstance(value, list):
                segments.extend(str(x) for x in value if x)
            elif isinstance(value, str):
                segments.append(value)
        text = "\n".join(seg for seg in segments if seg)
    elif content_type == "equation":
        text_candidates: list[str] = []
        latex = item.get("latex")
        if isinstance(latex, str) and latex.strip():
            text_candidates.append(latex.strip())
        desc = item.get("text")
        if isinstance(desc, str) and desc.strip():
            text_candidates.append(desc.strip())
        text = "\n".join(text_candidates)
    elif content_type == "image":
        captions: list[str] = []
        for key in ("image_caption", "image_description", "image_footnote"):
            value = item.get(key)
            if isinstance(value, list):
                captions.extend(str(x) for x in value if x)
            elif isinstance(value, str):
                captions.append(value)
        text = "\n".join(captions)
    else:
        text = str(item.get("text") or "")
    return text.strip()


def _build_docling_json(
    *,
    doc_id: str,
    pdf_filename: str,
    content_list: Sequence[Mapping[str, object]],
) -> dict:
    texts = []
    children_refs = []
    for idx, item in enumerate(content_list):
        text = _coerce_text(item)
        if len(text) < 80:
            continue
        page_idx = item.get("page_idx")
        page_no = _int_or_default(page_idx, 0) + 1
        entry = {
            "self_ref": f"#/texts/{idx}",
            "text": text,
            "label": str(item.get("type") or "text"),
            "content_layer": "body",
            "prov": [
                {
                    "page_no": page_no,
                    "bbox": {},
                    "charspan": None,
                    "coord_origin": "top-left",
                }
            ],
        }
        texts.append(entry)
        children_refs.append({"$ref": entry["self_ref"]})

    pages = {str(_int_or_default(item.get("page_idx"), 0) + 1): {} for item in content_list if item.get("page_idx") is not None}

    return {
        "schema_name": "MineruFallbackDocument",
        "version": "1.0",
        "name": doc_id,
        "origin": {
            "filename": pdf_filename,
        },
        "furniture": {
            "self_ref": "#/furniture",
            "children": [],
            "content_layer": "furniture",
            "name": "_root_",
            "label": "unspecified",
        },
        "body": {
            "self_ref": "#/body",
            "children": children_refs,
        },
        "groups": [],
        "texts": texts,
        "pictures": [],
        "tables": [],
        "key_value_items": [],
        "form_items": [],
        "pages": pages,
    }


def _write_doctags(path: Path, doc_id: str, texts: Iterable[Mapping[str, object]]) -> None:
    lines = [f"<docsource>MinerU fallback for {escape(doc_id)}</docsource>"]
    for item in texts:
        prov = item.get("prov") or []
        page = 0
        if isinstance(prov, list) and prov:
            page = _int_or_default(prov[0].get("page_no"), 1)
        snippet = escape((item.get("text") or "")[:180])
        lines.append(f"<text page=\"{page}\">{snippet}</text>")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def run_mineru(
    pdf_path: Path,
    output_dir: Path,
    *,
    doc_id: str,
    method: str = "auto",
    lang: str = "en",
    timeout: int = 900,
) -> ParseResult:
    """Invoke MinerU CLI and emit Docling-compatible artefacts."""

    mineru_cmd = _ensure_mineru_cli()

    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp_output = Path(tmp_dir)
        cmd = [
            mineru_cmd,
            "-p",
            str(pdf_path),
            "-o",
            str(tmp_output),
            "-m",
            method,
            "-l",
            lang,
        ]
        try:
            completed = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=timeout,
                check=False,
            )
        except subprocess.TimeoutExpired as exc:
            raise ParseError(f"MinerU timed out after {timeout}s") from exc

        if completed.returncode != 0:
            raise ParseError(
                f"MinerU failed ({completed.returncode}): {completed.stderr.strip()}"
            )

        pdf_stem = pdf_path.stem
        content_list, markdown = _load_mineru_outputs(tmp_output, pdf_stem, method)

        normalization_dir = output_dir
        normalization_dir.mkdir(parents=True, exist_ok=True)

        docling_json = _build_docling_json(
            doc_id=doc_id,
            pdf_filename=pdf_path.name,
            content_list=content_list,
        )
        json_path = normalization_dir / f"{doc_id}.json"
        json_path.write_text(json.dumps(docling_json, ensure_ascii=False, indent=2), encoding="utf-8")

        md_path = normalization_dir / f"{doc_id}.md"
        md_path.write_text(markdown or "", encoding="utf-8")

        doctags_path = normalization_dir / f"{doc_id}.doctags"
        _write_doctags(doctags_path, doc_id, docling_json.get("texts", []))

        return ParseResult(
            parser="mineru",
            output_dir=normalization_dir,
            artifacts={
                ".json": json_path,
                ".md": md_path,
                ".doctags": doctags_path,
            },
        )


def _load_mineru_outputs(
    base_dir: Path, file_stem: str, method: str = "auto"
) -> tuple[list[dict], str]:
    """Read MinerU JSON + markdown outputs."""

    json_path = base_dir / f"{file_stem}_content_list.json"
    md_path = base_dir / f"{file_stem}.md"
    alt_dir = base_dir / file_stem / method
    if alt_dir.exists():
        json_path = alt_dir / f"{file_stem}_content_list.json"
        md_path = alt_dir / f"{file_stem}.md"

    if not json_path.exists():
        raise ParseError(f"MinerU content list missing: {json_path}")
    if not md_path.exists():
        raise ParseError(f"MinerU markdown missing: {md_path}")

    content_list = json.loads(json_path.read_text(encoding="utf-8"))
    markdown = md_path.read_text(encoding="utf-8")
    if not isinstance(content_list, list):
        raise ParseError("Unexpected MinerU content list format")

    return content_list, markdown
