# Docling + LightRAG Adaptive Ingestion

> **📦 Lightweight Development Copy**  
> This is a minimal version for development, testing, and AI-assisted refactoring.  
> Contains **3 sample papers** and complete codebase (~68 MB).  
> See `data/SAMPLE_DATA.md` for sample paper details.

LightRAG now ingests research papers one at a time, with Docling providing the raw markdown/JSON and a local TF-IDF model trimming paragraphs before we hand chunks to LightRAG. The goal is to slash token counts and API calls while keeping provenance intact.

## Quick Start

```bash
# 1. Clone and setup
git clone <your-repo-url>
cd RAG_DOCLING_LIGHTRAG
python -m venv .venv && source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure
cp .env.example .env
# Edit .env and add your GOOGLE_API_KEY

# 4. Test with sample data
python scripts/query_local_rag.py "What are the main findings?" --skip-llm --top-k 5
```

## Documentation

- **[ARCHITECTURE.md](ARCHITECTURE.md)** - System design, data flow, and components
- **[TESTING_GUIDE.md](TESTING_GUIDE.md)** - Comprehensive testing procedures
- **[data/SAMPLE_DATA.md](data/SAMPLE_DATA.md)** - Sample papers included in this copy

## Sample Papers

This copy includes 3 papers for testing:
1. **Wandelt_2025** (196 KB) - Small paper for quick testing
2. **1-s2.0-S2213343717304542-main** (7.8 MB) - Medium research paper
3. **Amhamed_2024_SAFE_Simulations** (43 MB) - Large paper with tables

Full dataset (147 papers, 12.7 GB) available separately.

## At A Glance

- The LightRAG working dir in `.env` defaults to `rag_storage/` (the primary active store).
- Every new Docling parse writes to `data/docling_out/<doc_id>/`. We immediately run the TF-IDF driven preprocessing stack (`derived_docs/`, `scored_docs/`, `adaptive_chunks/`) before ingestion.
- `lightRAG_store/vector_store/` is the home of the fitted TF-IDF vectorizer and local retrieval embeddings (default: `BAAI/bge-base-en-v1.5`). Both `score_sections.py` and `query_local_rag.py` rely on it.
- LightRAG ingestion now uses the local retrieval encoder for chunk embeddings; knowledge-graph extraction is disabled by default to avoid LLM quotas (set `ENABLE_KG=true` if you want to re-enable Gemma-based extraction).
- Interactive queries rerank the hybrid results with `allenai/specter2` for extra scientific precision (disable with `--no-rerank`).

## Directory Layout

### Active Directories
- `config/` – global YAML configuration (Docling, LightRAG).
- `data/pdf_raw/` – optional staging area if you copy PDFs into the repo.
- `data/docling_out/` – Docling JSON, doctags, markdown per document.
- `derived_docs/` – Docling markdown split into tagged sections.
- `scored_docs/` – paragraphs kept/trimmed per section using local TF-IDF.
- `adaptive_chunks/` – final chunk definitions consumed by LightRAG ingestion.
- `rag_storage/` – **PRIMARY** LightRAG JSON KV store (matches `.env::WORKING_DIR`).
- `lightRAG_store/` – upstream LightRAG repo plus `vector_store/` artefacts.
- `scripts/` – automation for Docling, preprocessing, ingestion, scoring, benching.
- `evidence_logs/` – ingestion manifests, QC notes, provenance audits.
- `plans/` – planning documents for system improvements and ingestion batches.
- `query_working_dir/` – saved retrieval logs from `query_local_rag.py`.
  - `query_working_dir/OLD/` – archived query logs from earlier iterations.
  - `query_working_dir/citation_queries_20251019/` – organized citation queries for manuscript review.

### Archive & Legacy Directories
- `docs/` – consolidated documentation (readmes, plans, evaluation notes).
  - `docs/archive/` – backup versions of documentation files.
- `logs/` – application logs (lightrag.log rotation) and incremental ingestion logs.
- `legacy/` – deprecated files and folders retained for reference.
  - `legacy/storage/` – old storage implementations (`local_rag_storage/`, `test_rag_storage/`).
  - `legacy/backups/` – old rag_storage backup tarballs and folders.
  - `legacy/temp/` – temporary files and test data.
  - `legacy/bench_outputs/` – historical model benchmark outputs.
- `backups/` – active backup snapshots (e.g., `local_rag_storage_20251015T193607Z/`).

## Environment Setup

- Create and activate a virtual environment (`uv venv .venv` or `python -m venv .venv`).
- Install dependencies: `uv pip install -r requirements.txt`.
- Install `sentence-transformers` plus an Apple Silicon friendly PyTorch build (e.g. `pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu` or the Metal build) so local embedding models can run on CPU/MPS.
- Copy `.env.example` to `.env`, then populate at least:
  - `GOOGLE_API_KEY` for Gemma/Gemini embedding + completion,
  - `WORKING_DIR` if you want to target a non-default LightRAG store.
- The LightRAG repo is vendored under `lightRAG_store/src/LightRAG_repo/`; no extra clone is required, but keep it updated if upstream changes matter.

## End-to-End Flow

1. **Parse with Docling**
   - Preferred: `python scripts/parse_pdf.py /path/to/file.pdf --doc-id <doc_id>`  
     `parse_pdf.py` will run Docling and transparently fall back to MinerU when Docling stalls. Use `--parser mineru` or `--parser docling` to force a specific backend. MinerU requires `pip install "mineru[core]"` and the `mineru` CLI in `PATH`.
   - Manual Docling run: `source .venv/bin/activate && docling --to json --to md --to doctags --no-ocr --output data/docling_out/<doc_id> /path/to/file.pdf`
   - Batch: maintain `data/pdf_manifest.csv` and run `scripts/run_docling_batch.sh` (reads SAF research folders via `SOURCE_ROOT` if PDFs are not copied locally).
   - Track runs in `evidence_logs/docling_runs.csv`; update manifest states with `python scripts/update_manifest_status.py` and audit coverage via `python scripts/report_docling_status.py`.
   - Add bibliographic context to doctags when needed: `python scripts/enrich_doctags_metadata.py <doc_id> --doi <doi>`

2. **Keep the TF-IDF model fresh**
   - For append-only updates after ingestion, run  
     `python scripts/update_vector_store_incremental.py --doc-id <new_doc_id> [--doc-id <...>] --manifest logs/incremental_ingest/latest.json`  
     This appends chunk metadata, TF-IDF rows, and embeddings without retraining; use `--skip-*` flags to target individual artefacts.
   - When a LightRAG store changes, rebuild the compact lexical + embedding cache:  
     `python scripts/build_vector_store_small.py --working-dir ${WORKING_DIR:-rag_storage} --output-dir lightRAG_store/vector_store`
   - Alternatively, rebuild from raw ingestion batches with `python scripts/build_tfidf_store.py` (uses `lightRAG_store/ingest_batches/docling_batch_*.jsonl`).
   - The resulting `tfidf_vectorizer.joblib` is what `score_sections.py` uses to decide which paragraphs survive.

3. **Adaptive preprocessing stack**
   - **Sectioning**  
     `python scripts/preprocess_sections.py --doc-root data/docling_out --output-dir derived_docs --limit 5`  
     The script:
       - Detects headings (markdown, all caps, dotted leaders),
       - Tags sections (`detail`, `big_chunk`, skips references/appendices/acknowledgements),
       - Drops boilerplate (captions, obvious footers).
   - **Paragraph scoring**  
     `python scripts/score_sections.py --derived-dir derived_docs --output-dir scored_docs --top-k 2 --percentile 40`  
     - Loads the TF-IDF vectorizer from `lightRAG_store/vector_store/tfidf_vectorizer.joblib`.
     - Marks the strongest paragraphs and stats per section so we can balance recall vs. cost. Tune `--top-k` and `--percentile` based on spot checks.
   - **Chunk synthesis**  
     `python scripts/adaptive_chunker.py --derived-dir derived_docs --scored-dir scored_docs --output-dir adaptive_chunks --detail-chunk-size 1600 --detail-overlap 20 --big-chunk-size 3000`  
     - Applies the scored paragraphs, keeps references as single-pass chunks, gives introductions larger budgets, and records before/after token counts in `stats`.

4. **Ingest into LightRAG**
   - `python scripts/ingest_lightrag.py --adaptive-dir adaptive_chunks --limit 1 --max-gleaning 0`
   - Highlights:
   - Chunk embeddings are generated locally via `BAAI/bge-base-en-v1.5` (configurable through `LOCAL_RETRIEVAL_MODEL`); if you export `ENABLE_KG=true`, Gemma (`gemma-3-27b-it`) will also run entity extraction for knowledge-graph features.
     - `adaptive_chunks/<doc_id>.json` overrides LightRAG’s default tokenizer-based chunking through a custom `chunking_func`.
     - Use `--doc-id <id>` (repeatable) to target specific papers, and `--no-skip-existing` to reprocess items already marked `processed` in `kv_store_doc_status.json`.
   - After ingestion:
     - Rebuild the TF-IDF cache (`build_vector_store_small.py`) so the new chunks influence future paragraph scoring and local queries.

5. **Query & QC**
 - Hybrid retrieval with Specter2 rerank and length-aware filtering:  
   `python scripts/query_local_rag.py "How is hydrothermal liquefaction scaled?" --top-k 5 --semantic-weight 0.4`
   - Uses TF-IDF + local BGE embeddings for recall, then reorders the top contexts with `allenai/specter2` (disable with `--no-rerank`).
   - Short boilerplate chunks are filtered automatically; tune `--min-words` (default 25) or increase `--initial-k` to widen the candidate pool before pruning.
  - Add `--skip-llm` when you just want the ranked chunks logged without calling Gemma; the markdown log still captures scores, provenance, and raw text.
  - **Filter by document**: Use `--filter-doc-id <doc_id>` (repeatable) to limit results to specific papers:  
    `python scripts/query_local_rag.py "What are the SAFE simulation results?" --filter-doc-id Amhamed_2024_SAFE_Simulations --top-k 10`  
    Filtering occurs after hybrid retrieval but before reranking, ensuring you only see chunks from the specified document(s).
  - The script logs prompts, contexts, provenance, rerank scores, and Gemini answers to `query_working_dir/`.
  - For provenance spot checks, use `python scripts/extract_quote.py <doc_id> "snippet"`.

## Incremental Vector Store Updates

- `python scripts/update_vector_store_incremental.py --doc-id <doc_id_1> --doc-id <doc_id_2>` appends chunk metadata, TF-IDF rows, and retrieval embeddings for the provided documents. Use `--manifest logs/incremental_ingest/<timestamp>.json` to log new chunk IDs and `--skip-*` flags to run partial updates.
- The wrapper delegates to `scripts/update_chunk_metadata.py`, `scripts/update_tfidf_incremental.py`, and `scripts/update_embeddings_incremental.py` if you need to run a single artefact stage (for example, re-encoding embeddings after a model swap).
- When ingesting locally, you can relax the embedding worker timeouts to avoid spurious failures on long documents:  
  `EMBEDDING_TIMEOUT=240 EMBEDDING_FUNC_MAX_ASYNC=2 LOCAL_EMBED_BATCH_SIZE=4 python scripts/ingest_lightrag.py --doc-id <doc_id>`
- Bibliographic enrichment can be run incrementally as well:  
  `python scripts/enrich_chunk_metadata.py --doc-id <doc_id>` merges entries from `doc_bibliography_metadata.json` into `chunk_metadata.jsonl` without touching other documents.
- Full rebuilds (`scripts/build_vector_store_small.py`) remain available when you need to refit the TF-IDF model or wipe/reseed the store.

## Supporting Utilities

- `python scripts/report_chunk_counts.py --doc-root data/docling_out --chunk-size 1200 --chunk-overlap 100` forecasts LightRAG chunk counts before adaptive trimming.
- `python scripts/build_manifest.py` and `scripts/run_docling_batch.sh` keep the manifest in sync with SAF research folders.
- `python scripts/report_docling_status.py` summarises parse coverage.
- `python scripts/bench_openrouter.py` and `python scripts/test_gemini_api.py` provide quick health checks for completion providers (even though ingestion now uses Gemma, the bench script is handy for comparing alternatives).
- `PLAN_adaptive_chunking.md` chronicles the cost-reduction strategy and is a good refresher before changing defaults.

## Maintenance Notes

- When Docling upgrades, make sure the pinned `accelerate` version remains compatible (`docling` 2.55.1 currently works with `accelerate<0.35`).
- Re-run `build_vector_store_small.py` after every ingestion batch so TF-IDF scoring sees the latest LightRAG content.
- With `ENABLE_KG` unset/false, ingestion skips the entity-extraction LLM and builds only the vector index; set `ENABLE_KG=true` if you need the knowledge graph and can tolerate slower, quota-limited runs.
- The optional entity-extraction prompt uses compact few-shot examples to reduce per-chunk token load; if you add new examples, keep them concise so Gemma stays within quota.
- Local model defaults: `LOCAL_RETRIEVAL_MODEL=BAAI/bge-base-en-v1.5` and `LOCAL_RERANK_MODEL=allenai/specter2`. Adjust these (and `LOCAL_EMBED_DEVICE`, `LOCAL_EMBED_BATCH_SIZE`) if you want different domain encoders.
- For ad-hoc single-document workflows, you can call the preprocessing modules directly from Python (see the snippets in `query_working_dir/query_*.md`).
- `rag_storage/kv_store_doc_status.json` is the source of truth for which docs LightRAG has processed; confirm a document is marked `processed` before cleaning up intermediate artefacts.
