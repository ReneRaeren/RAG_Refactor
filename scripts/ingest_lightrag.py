"""Ingest Docling outputs into LightRAG using local embeddings and Gemma completions."""
from __future__ import annotations

import argparse
import asyncio
import os
import sys
from pathlib import Path
from typing import Iterable, List, Dict

import contextvars
import json

import google.generativeai as genai
import httpx
import logging
import numpy as np
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
LIGHTRAG_SRC = PROJECT_ROOT / "lightRAG_store" / "src" / "LightRAG_repo"
if str(LIGHTRAG_SRC) not in sys.path:
    sys.path.insert(0, str(LIGHTRAG_SRC))

from lightrag import LightRAG  # type: ignore
from lightrag.utils import EmbeddingFunc, setup_logger  # type: ignore
from lightrag.operate import chunking_by_token_size  # type: ignore
from lightrag.kg.shared_storage import initialize_pipeline_status  # type: ignore

from scripts.local_models import encode_retrieval

ROOT_DIR = Path(__file__).resolve().parents[1]
DOCLING_OUT_DIR = ROOT_DIR / "data" / "docling_out"
DEFAULT_WORKING_DIR = ROOT_DIR / "rag_storage"
DEFAULT_EMBED_DIM = int(os.getenv("LOCAL_RETRIEVAL_DIM", "768"))


def iter_markdown_docs(
    limit: int | None = None, doc_ids: set[str] | None = None
) -> Iterable[tuple[str, Path]]:
    count = 0
    for md_path in sorted(DOCLING_OUT_DIR.glob("*/**/*.md")):
        if limit is not None and count >= limit:
            break
        doc_id = md_path.stem
        if doc_ids is not None and doc_id not in doc_ids:
            continue
        yield doc_id, md_path
        count += 1


async def local_embed(texts: List[str]) -> np.ndarray:
    def call() -> np.ndarray:
        return encode_retrieval(texts)

    return await asyncio.to_thread(call)


def format_prompt(
    prompt: str, system_prompt: str | None, history: List[Dict[str, str]] | None
) -> str:
    sections: List[str] = []
    if system_prompt:
        sections.append(f"System:\n{system_prompt.strip()}")
    if history:
        for turn in history:
            role = turn.get("role", "assistant").capitalize()
            content = turn.get("content", "").strip()
            if content:
                sections.append(f"{role}:\n{content}")
    sections.append(f"User:\n{prompt.strip()}")
    return "\n\n".join(sections)


async def gemini_complete(
    prompt: str,
    system_prompt: str | None = None,
    history_messages: List[Dict[str, str]] | None = None,
    **_: object,
) -> str:
    model_name = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
    formatted = format_prompt(prompt, system_prompt, history_messages)

    def call() -> str:
        model = genai.GenerativeModel(model_name)
        response = model.generate_content(formatted)
        return response.text or ""

    return await asyncio.to_thread(call)


async def noop_complete(
    *_: object,
    **__: object,
) -> str:
    return ""


async def _ensure_chunk_doc_ids(
    rag: LightRAG, doc_id: str, fallback_file_path: str
) -> None:
    """Populate missing doc_id fields for chunks belonging to *doc_id*."""

    try:
        status = await rag.doc_status.get_by_id(doc_id)
    except Exception as exc:  # pragma: no cover - defensive logging
        logging.warning("Failed to read status for %s: %s", doc_id, exc)
        return

    if not status:
        logging.debug("No doc status found for %s; skipping chunk backfill", doc_id)
        return

    file_path_hint = status.get("file_path")
    chunk_ids = status.get("chunks_list") or []
    if not chunk_ids:
        logging.debug("No chunks registered for %s; nothing to backfill", doc_id)
        return

    chunk_map: dict[str, dict[str, object]] = {}
    pending_ids = list(chunk_ids)
    attempts = 0
    max_attempts = 5

    while pending_ids and attempts < max_attempts:
        chunk_records = await rag.text_chunks.get_by_ids(pending_ids)
        still_pending: list[str] = []
        for chunk_id, chunk_data in zip(pending_ids, chunk_records):
            if chunk_data:
                chunk_map[chunk_id] = chunk_data
            else:
                still_pending.append(chunk_id)

        if not still_pending:
            break

        attempts += 1
        pending_ids = still_pending
        await asyncio.sleep(0.4 * attempts)

    updates: dict[str, dict[str, object]] = {}

    for chunk_id, chunk_data in chunk_map.items():
        if not chunk_data:
            continue

        existing_id = chunk_data.get("doc_id")
        if existing_id == doc_id:
            continue
        if existing_id and existing_id != doc_id:
            logging.debug(
                "Chunk %s already mapped to %s; leaving as-is",
                chunk_id,
                existing_id,
            )
            continue

        updated_chunk = dict(chunk_data)
        updated_chunk["doc_id"] = doc_id
        updated_chunk.setdefault("full_doc_id", doc_id)
        updated_chunk.setdefault("file_path", file_path_hint or fallback_file_path)
        updated_chunk.pop("_id", None)
        updates[chunk_id] = updated_chunk

    if updates:
        await rag.text_chunks.upsert(updates)
        logging.debug(
            "Stamped doc_id for %s chunk(s) belonging to %s", len(updates), doc_id
        )

    if pending_ids:
        logging.debug(
            "Skipped %s chunk(s) for %s because they never materialized",
            len(pending_ids),
            doc_id,
        )


def _stamp_doc_ids_on_disk(working_dir: Path) -> None:
    """Ensure persisted chunks always include a doc_id field."""

    text_chunks_path = working_dir / "kv_store_text_chunks.json"
    if not text_chunks_path.exists():
        return

    try:
        chunk_store = json.loads(text_chunks_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:  # pragma: no cover - defensive logging
        logging.warning("Failed to parse %s: %s", text_chunks_path, exc)
        return

    doc_status_path = working_dir / "kv_store_doc_status.json"
    doc_status: dict[str, dict[str, object]] = {}
    if doc_status_path.exists():
        try:
            doc_status = json.loads(doc_status_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:  # pragma: no cover - defensive logging
            logging.warning("Failed to parse %s: %s", doc_status_path, exc)

    file_path_to_doc = {
        str(info.get("file_path")): doc_id
        for doc_id, info in doc_status.items()
        if info and info.get("file_path")
    }

    patched = 0
    for chunk_id, payload in chunk_store.items():
        if not isinstance(payload, dict):
            continue

        if payload.get("doc_id"):
            continue

        candidate = payload.get("full_doc_id")
        if candidate and candidate in doc_status:
            payload["doc_id"] = candidate
            patched += 1
            continue

        file_path = payload.get("file_path")
        if candidate is None and file_path:
            candidate = file_path_to_doc.get(str(file_path))

        if candidate:
            payload["doc_id"] = candidate
            if not payload.get("full_doc_id"):
                payload["full_doc_id"] = candidate
            patched += 1

    if patched:
        text_chunks_path.write_text(
            json.dumps(chunk_store, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        logging.info("Backfilled doc_id for %s chunk(s) on disk", patched)

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

# Context variables for adaptive chunking
_adaptive_doc_id: contextvars.ContextVar[str | None] = contextvars.ContextVar(
    "adaptive_doc_id", default=None
)
_adaptive_dir_ctx: contextvars.ContextVar[Path | None] = contextvars.ContextVar(
    "adaptive_dir", default=None
)


def adaptive_chunking_func(
    tokenizer,
    content: str,
    split_by_character: str | None,
    split_by_character_only: bool,
    overlap_token_size: int,
    chunk_token_size: int,
):
    doc_id = _adaptive_doc_id.get()
    adaptive_dir = _adaptive_dir_ctx.get()
    if doc_id is None or adaptive_dir is None:
        return chunking_by_token_size(
            tokenizer,
            content,
            split_by_character,
            split_by_character_only,
            overlap_token_size,
            chunk_token_size,
        )

    adaptive_path = adaptive_dir / f"{doc_id}.json"
    if not adaptive_path.exists():
        return chunking_by_token_size(
            tokenizer,
            content,
            split_by_character,
            split_by_character_only,
            overlap_token_size,
            chunk_token_size,
        )

    try:
        data = json.loads(adaptive_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        logging.warning("Failed to parse adaptive chunk file %s: %s", adaptive_path, exc)
        return chunking_by_token_size(
            tokenizer,
            content,
            split_by_character,
            split_by_character_only,
            overlap_token_size,
            chunk_token_size,
        )

    chunks = []
    for order, chunk in enumerate(data.get("chunks", [])):
        chunk_text = chunk.get("content", "")
        if not chunk_text.strip():
            continue
        token_count = chunk.get("token_count")
        if token_count is None:
            token_count = len(tokenizer.encode(chunk_text))
        chunks.append(
            {
                "tokens": token_count,
                "content": chunk_text,
                "chunk_order_index": order,
            }
        )

    if not chunks:
        logging.warning(
            "Adaptive chunk file %s produced no chunks; falling back to default chunking.",
            adaptive_path,
        )
        return chunking_by_token_size(
            tokenizer,
            content,
            split_by_character,
            split_by_character_only,
            overlap_token_size,
            chunk_token_size,
        )

    return chunks


async def openrouter_complete(
    prompt: str,
    system_prompt: str | None = None,
    history_messages: List[Dict[str, str]] | None = None,
    **_: object,
) -> str:
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        raise RuntimeError("OPENROUTER_API_KEY missing; cannot call OpenRouter.")

    model = os.getenv("OPENROUTER_MODEL", "x-ai/grok-code-fast-1")

    messages: List[Dict[str, str]] = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    if history_messages:
        for turn in history_messages:
            role = turn.get("role") or "user"
            content = turn.get("content", "")
            if content:
                messages.append({"role": role, "content": content})
    messages.append({"role": "user", "content": prompt})

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "Accept": "application/json",
        # optional but recommended fields
        "HTTP-Referer": os.getenv("OPENROUTER_REFERER", "https://openrouter.ai"),
        "X-Title": os.getenv("OPENROUTER_TITLE", "LightRAG"),
    }

    payload = {
        "model": model,
        "messages": messages,
        "stream": False,
    }

    timeout = float(os.getenv("OPENROUTER_TIMEOUT", "120"))
    max_attempts = int(os.getenv("OPENROUTER_RETRIES", "2"))

    for attempt in range(1, max_attempts + 1):
        try:
            async with httpx.AsyncClient(timeout=timeout) as client:
                response = await client.post(OPENROUTER_URL, headers=headers, json=payload)

            response.raise_for_status()
            data = response.json()

            choices = data.get("choices", [])
            if not choices:
                logging.warning("OpenRouter response missing choices: %s", data)
                return ""

            content = choices[0].get("message", {}).get("content", "")
            return content or ""

        except httpx.HTTPStatusError as exc:
            status = exc.response.status_code
            body_preview = exc.response.text[:200]
            logging.warning(
                "OpenRouter HTTP %s on attempt %s/%s: %s",
                status,
                attempt,
                max_attempts,
                body_preview,
            )
            if status in {429, 500, 502, 503, 504} and attempt < max_attempts:
                await asyncio.sleep(1.5 * attempt)
                continue
            return ""
        except ValueError as exc:
            # JSON decode failure
            logging.warning(
                "OpenRouter returned non-JSON response on attempt %s/%s: %s",
                attempt,
                max_attempts,
                getattr(locals().get("response", None), "text", "")[:200],
            )
            if attempt < max_attempts:
                await asyncio.sleep(1.0)
                continue
            return ""
        except Exception as exc:  # pragma: no cover - network anomalies
            logging.warning(
                "OpenRouter request failed on attempt %s/%s: %s",
                attempt,
                max_attempts,
                exc,
            )
            if attempt < max_attempts:
                await asyncio.sleep(1.0)
                continue
            return ""

    return ""


async def ingest_documents(
    limit: int | None = None,
    skip_existing: bool = True,
    *,
    chunk_size: int,
    chunk_overlap: int,
    max_gleaning: int,
    adaptive_dir: Path,
    doc_ids: set[str] | None = None,
    enable_kg: bool = False,
) -> None:
    working_dir = Path(os.getenv("WORKING_DIR", DEFAULT_WORKING_DIR))
    working_dir.mkdir(parents=True, exist_ok=True)

    embedding = EmbeddingFunc(embedding_dim=DEFAULT_EMBED_DIM, func=local_embed)

    use_adaptive = adaptive_dir.exists()
    if use_adaptive:
        logging.info("Adaptive chunk directory detected at %s", adaptive_dir)
        dir_token = _adaptive_dir_ctx.set(adaptive_dir)
        chunking_func = adaptive_chunking_func
    else:
        dir_token = None
        chunking_func = chunking_by_token_size

    if not enable_kg:
        logging.info("Knowledge graph extraction disabled; skipping LLM entity extraction.")

    rag = LightRAG(
        working_dir=str(working_dir),
        embedding_func=embedding,
        llm_model_func=gemini_complete if enable_kg else noop_complete,
        chunk_token_size=chunk_size,
        chunk_overlap_token_size=chunk_overlap,
        entity_extract_max_gleaning=max(0, max_gleaning if enable_kg else 0),
        chunking_func=chunking_func,
        enable_llm_cache_for_entity_extract=enable_kg,
    )

    await rag.initialize_storages()
    await initialize_pipeline_status()

    docs_iter = list(iter_markdown_docs(limit, doc_ids))
    for doc_id, md_path in docs_iter:
        text = md_path.read_text(encoding="utf-8").strip()
        if not text:
            continue

        file_source = str(md_path.relative_to(ROOT_DIR))

        if skip_existing:
            existing = await rag.doc_status.get_doc_by_file_path(file_source)
            if existing and existing.get("status") == "processed":
                continue

        if use_adaptive:
            token = _adaptive_doc_id.set(doc_id)
        else:
            token = None

        await rag.ainsert(
            text,
            ids=doc_id,
            file_paths=file_source,
        )

        if token is not None:
            _adaptive_doc_id.reset(token)

        await _ensure_chunk_doc_ids(rag, doc_id, file_source)

    await rag.finalize_storages()
    _stamp_doc_ids_on_disk(working_dir)
    if dir_token is not None:
        _adaptive_dir_ctx.reset(dir_token)


def main() -> None:
    parser = argparse.ArgumentParser(description="Ingest Docling outputs into LightRAG")
    parser.add_argument("--limit", type=int, default=None, help="Optional limit on number of documents")
    parser.add_argument(
        "--no-skip-existing",
        action="store_true",
        help="Reinsert documents even if already processed",
    )
    default_chunk_size = int(os.getenv("CHUNK_SIZE", "1200"))
    default_chunk_overlap = int(os.getenv("CHUNK_OVERLAP_SIZE", "100"))
    # Default to selective gleaning (second pass only for low-confidence chunks).
    default_max_gleaning = 1
    parser.add_argument(
        "--chunk-size",
        type=int,
        default=default_chunk_size,
        help=f"Maximum tokens per chunk (default: {default_chunk_size})",
    )
    parser.add_argument(
        "--chunk-overlap",
        type=int,
        default=default_chunk_overlap,
        help=f"Token overlap between chunks (default: {default_chunk_overlap})",
    )
    parser.add_argument(
        "--max-gleaning",
        type=int,
        default=default_max_gleaning,
        help=f"Additional extraction passes per chunk (default: {default_max_gleaning})",
    )
    parser.add_argument(
        "--adaptive-dir",
        type=Path,
        default=Path("adaptive_chunks"),
        help="Directory containing adaptive chunk definitions (default: adaptive_chunks/).",
    )
    parser.add_argument(
        "--doc-id",
        action="append",
        default=None,
        help="Limit ingestion to the specified doc ID (repeatable).",
    )
    args = parser.parse_args()

    if args.chunk_overlap < 0 or args.chunk_size <= 0:
        parser.error("chunk-size must be positive and chunk-overlap cannot be negative.")
    if args.chunk_overlap >= args.chunk_size:
        parser.error("chunk-overlap must be smaller than chunk-size.")
    if args.max_gleaning < 0:
        parser.error("max-gleaning cannot be negative.")

    load_dotenv(ROOT_DIR / ".env")
    enable_kg = os.getenv("ENABLE_KG", "false").lower() in {"1", "true", "yes"}
    api_key = os.getenv("GOOGLE_API_KEY")
    if enable_kg:
        if not api_key:
            raise RuntimeError("GOOGLE_API_KEY is required when ENABLE_KG is true.")
        genai.configure(api_key=api_key)
    elif not api_key:
        logging.warning("GOOGLE_API_KEY not set; proceeding with KG extraction disabled.")

    setup_logger("lightrag", level=os.getenv("LOG_LEVEL", "INFO"))

    logging.getLogger("lightrag").info(
        "entity_extract_max_gleaning default set to %s", default_max_gleaning
    )

    requested_ids = None
    if args.doc_id:
        requested_ids = {item for entry in args.doc_id for item in entry.split(",") if item.strip()}

    asyncio.run(
        ingest_documents(
            limit=args.limit,
            skip_existing=not args.no_skip_existing,
            chunk_size=args.chunk_size,
            chunk_overlap=args.chunk_overlap,
            max_gleaning=args.max_gleaning,
            adaptive_dir=args.adaptive_dir,
            doc_ids=requested_ids,
            enable_kg=enable_kg,
        )
    )


if __name__ == "__main__":
    main()
