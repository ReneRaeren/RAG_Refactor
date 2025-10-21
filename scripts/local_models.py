"""Shared helpers for local embedding and reranking models."""
from __future__ import annotations

import os
import threading
from typing import Iterable, Optional

import numpy as np
import torch
from adapters import AutoAdapterModel
from sentence_transformers import SentenceTransformer, models
from transformers import AutoTokenizer


DEFAULT_RETRIEVAL_MODEL = "BAAI/bge-base-en-v1.5"
DEFAULT_RERANK_MODEL = "allenai/specter2"
DEFAULT_BATCH_SIZE = int(os.getenv("LOCAL_EMBED_BATCH_SIZE", "8"))

_retrieval_model: Optional[SentenceTransformer] = None
_rerank_model: Optional[object] = None
_model_lock = threading.Lock()


def _detect_device() -> str:
    preferred = os.getenv("LOCAL_EMBED_DEVICE")
    if preferred:
        return preferred
    if torch.backends.mps.is_available():  # type: ignore[attr-defined]
        return "mps"
    if torch.cuda.is_available():
        return "cuda"
    return "cpu"


def get_retrieval_model() -> SentenceTransformer:
    global _retrieval_model
    with _model_lock:
        if _retrieval_model is None:
            model_name = os.getenv("LOCAL_RETRIEVAL_MODEL", DEFAULT_RETRIEVAL_MODEL)
            device = os.getenv("LOCAL_EMBED_DEVICE", "cpu")
            _retrieval_model = SentenceTransformer(model_name, device=device)
            max_length = os.getenv("LOCAL_RETRIEVAL_MAX_LENGTH")
            if max_length:
                _retrieval_model.max_seq_length = int(max_length)
        return _retrieval_model


class _Specter2Encoder:
    def __init__(self, device: str) -> None:
        self.device = device or "cpu"
        self.tokenizer = AutoTokenizer.from_pretrained("allenai/specter2_base")
        self.model = AutoAdapterModel.from_pretrained("allenai/specter2_base")
        adapter_name = self.model.load_adapter("allenai/specter2")
        self.model.set_active_adapters(adapter_name)
        self.model.to(self.device)

    def encode(
        self,
        texts: Iterable[str],
        *,
        batch_size: int | None = None,
        normalize_embeddings: bool = True,
        show_progress_bar: bool = False,
        convert_to_numpy: bool = True,
    ) -> np.ndarray:
        batch_size = batch_size or DEFAULT_BATCH_SIZE
        arrays = []
        iterator = list(texts)
        for start in range(0, len(iterator), batch_size):
            chunk = iterator[start : start + batch_size]
            inputs = self.tokenizer(
                chunk,
                padding=True,
                truncation=True,
                max_length=512,
                return_tensors="pt",
            ).to(self.device)
            with torch.no_grad():
                outputs = self.model(**inputs)
                embeddings = outputs.last_hidden_state.mean(dim=1)
            if normalize_embeddings:
                embeddings = torch.nn.functional.normalize(embeddings, p=2, dim=1)
            arrays.append(embeddings.cpu().numpy())

        features = np.vstack(arrays).astype(np.float32, copy=False)
        if not convert_to_numpy:
            return torch.from_numpy(features)  # type: ignore[return-value]
        return features


def _build_specter2_model(device: str) -> _Specter2Encoder:
    return _Specter2Encoder(device or "cpu")


def get_rerank_model() -> SentenceTransformer:
    global _rerank_model
    with _model_lock:
        if _rerank_model is None:
            model_name = os.getenv("LOCAL_RERANK_MODEL", DEFAULT_RERANK_MODEL)
            device = os.getenv("LOCAL_EMBED_DEVICE", "cpu")
            if model_name == "allenai/specter2":
                _rerank_model = _build_specter2_model(device)
            else:
                _rerank_model = SentenceTransformer(model_name, device=device)
            max_length = os.getenv("LOCAL_RERANK_MAX_LENGTH")
            if max_length:
                if isinstance(_rerank_model, SentenceTransformer):
                    _rerank_model.max_seq_length = int(max_length)
        return _rerank_model


def encode_retrieval(
    texts: Iterable[str], *, normalize: bool = True, batch_size: int | None = None
) -> np.ndarray:
    model = get_retrieval_model()
    vectors = model.encode(
        list(texts),
        batch_size=batch_size or DEFAULT_BATCH_SIZE,
        convert_to_numpy=True,
        normalize_embeddings=normalize,
        show_progress_bar=False,
    )
    return vectors.astype(np.float32, copy=False)


def encode_rerank(
    texts: Iterable[str], *, normalize: bool = True, batch_size: int | None = None
) -> np.ndarray:
    model = get_rerank_model()
    vectors = model.encode(  # type: ignore[call-arg]
        list(texts),
        batch_size=batch_size or DEFAULT_BATCH_SIZE,
        convert_to_numpy=True,
        normalize_embeddings=normalize,
        show_progress_bar=False,
    )
    return vectors.astype(np.float32, copy=False)
