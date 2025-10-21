"""Shared helpers for incremental vector store updates."""
from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, List, Mapping, Sequence


@dataclass(frozen=True)
class ChunkRecord:
    """Normalized representation of a chunk ready for metadata/vector updates."""

    chunk_id: str
    doc_id: str
    text: str
    metadata: Dict[str, object]
    provenance: List[object]


@dataclass(frozen=True)
class CollectionResult:
    """Outcome of collecting new chunk records from the LightRAG working store."""

    records: List[ChunkRecord]
    chunk_counts: Dict[str, int]
    skipped_existing: Dict[str, int]
    missing_doc_ids: List[str]
    missing_chunks: Dict[str, List[str]]


def _load_json(path: Path) -> Mapping[str, object]:
    if not path.exists():
        raise FileNotFoundError(f"Missing required store file: {path}")
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def load_existing_chunk_ids(metadata_path: Path) -> set[str]:
    """Read the existing chunk metadata JSONL to collect known chunk IDs."""

    existing_ids: set[str] = set()
    if not metadata_path.exists():
        return existing_ids

    with metadata_path.open(encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError:
                continue
            chunk_id = record.get("chunk_id")
            if isinstance(chunk_id, str):
                existing_ids.add(chunk_id)

    return existing_ids


def _collect_doc_metadata(
    doc_ids: Iterable[str], metadata_by_doc: Mapping[str, Mapping[str, object]]
) -> Dict[str, Dict[str, object]]:
    result: Dict[str, Dict[str, object]] = {}
    for doc_id in doc_ids:
        meta = metadata_by_doc.get(doc_id)
        if isinstance(meta, Mapping):
            result[doc_id] = dict(meta)
    return result


def _lookup_doc_metadata(
    doc_id_candidates: Iterable[str],
    metadata_by_doc: Mapping[str, Mapping[str, object]],
) -> Dict[str, object]:
    for candidate in doc_id_candidates:
        if candidate and candidate in metadata_by_doc:
            return dict(metadata_by_doc[candidate])
    return {}


def collect_new_chunk_records(
    doc_ids: Sequence[str],
    *,
    working_dir: Path,
    metadata_path: Path,
    doc_metadata_path: Path | None = None,
) -> CollectionResult:
    """Gather chunk records for the given `doc_ids` that are not yet in metadata."""

    if not doc_ids:
        raise ValueError("At least one --doc-id must be provided.")

    normalized_doc_ids = list(dict.fromkeys(doc_ids))
    existing_ids = load_existing_chunk_ids(metadata_path)

    doc_status = _load_json(working_dir / "kv_store_doc_status.json")
    if not isinstance(doc_status, Mapping):
        raise ValueError("Unexpected structure in kv_store_doc_status.json")

    chunk_store = _load_json(working_dir / "kv_store_text_chunks.json")
    if not isinstance(chunk_store, Mapping):
        raise ValueError("Unexpected structure in kv_store_text_chunks.json")

    doc_metadata: Mapping[str, Mapping[str, object]] = {}
    if doc_metadata_path and doc_metadata_path.exists():
        loaded = _load_json(doc_metadata_path)
        if isinstance(loaded, Mapping):
            doc_metadata = loaded  # type: ignore[assignment]

    records: List[ChunkRecord] = []
    chunk_counts: Dict[str, int] = {}
    skipped_existing: Dict[str, int] = {}
    missing_doc_ids: List[str] = []
    missing_chunks: Dict[str, List[str]] = {}

    for doc_id in normalized_doc_ids:
        status = doc_status.get(doc_id)
        if not isinstance(status, Mapping):
            missing_doc_ids.append(doc_id)
            continue

        chunk_ids = status.get("chunks_list")
        if not isinstance(chunk_ids, list):
            missing_chunks.setdefault(doc_id, [])
            continue

        default_file_path = status.get("file_path")

        for chunk_id in chunk_ids:
            if not isinstance(chunk_id, str):
                continue
            if chunk_id in existing_ids:
                skipped_existing[doc_id] = skipped_existing.get(doc_id, 0) + 1
                continue

            chunk_payload = chunk_store.get(chunk_id)
            if not isinstance(chunk_payload, Mapping):
                missing_chunks.setdefault(doc_id, []).append(chunk_id)
                continue

            chunk_doc_id = chunk_payload.get("doc_id") or chunk_payload.get("full_doc_id")
            chunk_doc_id = chunk_doc_id if isinstance(chunk_doc_id, str) else doc_id

            file_path = chunk_payload.get("file_path") or default_file_path
            file_path = file_path if isinstance(file_path, str) else ""

            metadata: Dict[str, object] = {}
            path_hint = Path(file_path) if file_path else None
            if file_path:
                metadata["file_path"] = file_path
                parent = path_hint.parent.name if path_hint else ""
                if parent:
                    metadata["folder"] = parent

            metadata.update(
                _lookup_doc_metadata(
                    (
                        chunk_doc_id,
                        doc_id,
                        path_hint.stem if path_hint else "",
                        path_hint.name if path_hint else "",
                        path_hint.parent.name if path_hint else "",
                    ),
                    doc_metadata,
                )
            )

            text = chunk_payload.get("content")
            if not isinstance(text, str):
                text = ""

            provenance = chunk_payload.get("provenance")
            if not isinstance(provenance, list):
                provenance = []

            records.append(
                ChunkRecord(
                    chunk_id=chunk_id,
                    doc_id=chunk_doc_id,
                    text=text,
                    metadata=metadata,
                    provenance=provenance,
                )
            )

            existing_ids.add(chunk_id)
            chunk_counts[doc_id] = chunk_counts.get(doc_id, 0) + 1

    return CollectionResult(
        records=records,
        chunk_counts=chunk_counts,
        skipped_existing=skipped_existing,
        missing_doc_ids=missing_doc_ids,
        missing_chunks=missing_chunks,
    )
