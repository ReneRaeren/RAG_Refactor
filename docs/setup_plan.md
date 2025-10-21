# Docling + LightRAG Local Deployment Plan

Goal: ingest 50–200 scientific PDFs, retrieve both semantic and exact quotes with page/table provenance, and output ISO 690-ready citations fully traceable to source snippets. Primary sources live under `/Users/renebuttgen/Paper_review_V3/research`, organized by thematic SAF folders (see §2.1).

## 1. Environment & Directory Layout
- Hardware: MacBook M3 (macOS 14+), 16 GB RAM recommended.
- Create base folders:
  - `~/Paper_review_V3/RAG_DOCLING_LIGHTRAG/data/pdf_raw` – staging area (symlinks or copies) pulling from `research/` subfolders.
  - `~/Paper_review_V3/RAG_DOCLING_LIGHTRAG/data/docling_out` – Docling JSON/DocTags/Markdown per paper.
- `~/Paper_review_V3/RAG_DOCLING_LIGHTRAG/lightRAG_store` – LightRAG runtime (configs, PGVector data, logs).
- `~/Paper_review_V3/RAG_DOCLING_LIGHTRAG/evidence_logs` – evaluation outputs, provenance snapshots.
- Version control (optional but recommended): initialise git to track configs and evaluation reports.

### 1.1 Secrets & Environment Variables
- Create a `.env` file in `RAG_DOCLING_LIGHTRAG/` (and add it to `.gitignore`) or export variables in your shell profile.
- Add the Google API key shared for Gemini services: `GOOGLE_API_KEY=AIzaSyC9VYT7vV1HAzDG3rvcbjWdCm2crh5ycW0`. This will authenticate both the Gemini embedding and generative models.
- Configure LightRAG to use Google Gemini 2.5 Flash (`model="gemini-2.5-flash"`) for completions to match the provided key. Upgrade to `gemini-2.5-pro` if you later need higher reasoning quality and accept the higher cost.
- If future services require alternate providers, add their keys (e.g. `OPENAI_API_KEY=...`) plus any base URLs/version variables.
- Keys will only be used locally; no additional secret storage is required beyond the `.env` file.
- Create a `.env.example` template alongside `.env` so future assistants know which variables to populate.
- Load these values before running ingestion or retrieval: e.g. `source .env` or use a task runner that reads `.env`.

## 2. Docling Parser Setup (Citation-Aware Parsing)
### 2.1 Source Corpus Map
- Root: `/Users/renebuttgen/Paper_review_V3/research`
- Key SAF collections (PDFs located directly or under `papers/`):
  - `1_SAF_from_algae_ALGAE_STRAINS/papers/**`
  - `1_SAF_from_algae_Aqueous_Phase/papers/**`
  - `1_SAF_from_algae_Biocrude_Processing/papers/**`
  - `1_SAF_from_algae_Catalyst_Durability` (check nested structure for PDFs)
  - `1_SAF_from_algae_H2_ATR_WGS/papers/**`
  - `1_SAF_from_algae_H2_Integration/papers/**`
  - `1_SAF_from_algae_HTL_Process/papers/**`
  - `1_SAF_from_algae_Harvesting_for_HTL/papers/**`
  - `1_SAF_from_algae_Jet_Fuel_Production/papers/**`
  - `1_SAF_from_algae_TEA_LCA/papers/**`
  - `1_SAF_from_algea_scienceOS/papers/**`
  - `1_saf_from_algae/**` (legacy folder with standalone PDFs)
  - Additional stray PDFs at `research/` root (e.g., `1-s2.0-S0960148119304768-main.pdf`, `greene-et-al-2025-...`)
- Maintain a manifest `data/pdf_manifest.csv` with columns: `folder`, `relative_path`, `doi`, `title`, `last_modified` to track ingestion status.

### 2.2 Installation & Configuration
1. **Install prerequisites**
   - `brew install poetry` (for Docling CLI) or use `pipx`.
   - Ensure Python 3.11+ available (`pyenv install 3.11.9` if needed).
2. **Install Docling**
   - `pip install "docling[vlm]"` (VLModel optional; omit `[vlm]` if OCR load is light).
3. **Baseline configuration**
   - Create `docling_config.yaml` capturing:
     - `export_formats: ["json", "doctags", "markdown"]`
     - `include_coordinates: true`
     - `ocr.strategy: auto`
     - `table.model: tableformer`
4. **Run a pilot parse**
   - `docling parse --config docling_config.yaml --input data/pdf_raw/sample.pdf --output data/docling_out/sample`
   - Verify outputs contain `pages[].blocks[].coordinates` and `tables[].cells[].coordinates`.
5. **Batch ingestion script**
   - Prepare `scripts/run_docling_batch.sh` to iterate across PDFs listed in `pdf_manifest.csv`, copying from the SAF folders as needed (or parsing in place with `--input` pointing to the full path). Log run metadata in `evidence_logs/docling_runs.csv`.
6. **Quality checks**
   - Spot-check 3–5 PDFs per SAF folder comparing `markdown` output against original; ensure multi-column layout preserved and tables intact.
   - Record findings in `evidence_logs/docling_qc.md` (page accuracy, OCR anomalies, etc.).

## 3. LightRAG Configuration (Hybrid Retrieval + Provenance)
1. **Environment**
   - Use `uv` or `poetry` per upstream instructions: `pip install uv && uv venv` then `uv pip install -r requirements.txt` inside `LightRAG` repo cloned to `RAG_DOCLING_LIGHTRAG/lightRAG_store/src`.
   - Install the Google Gemini SDK so LightRAG and helper scripts can call the API: `uv pip install google-generativeai httpx`. The `google-generativeai` client reads `GOOGLE_API_KEY` automatically.
   - If you prefer REST calls, note the base URL: `https://generativelanguage.googleapis.com/v1beta/`. Compose requests against endpoints such as `/models/gemini-2.5-flash:generateContent` and `/models/gemini-embedding-001:embedContent`, passing the API key as the `key` query parameter.
2. **Vector store**
   - Install PostgreSQL with PGVector support: `brew install postgresql@16` then `CREATE EXTENSION vector;` in the `light_rag` database.
   - Alternative lightweight option: use SQLite-based store for initial tests; migrate to PGVector before scaling to 200 PDFs.
3. **Indexing configuration**
   - In `config/settings.yaml`:
     - `chunk_size: 450`, `chunk_overlap: 100` to keep sentences intact.
     - `retrieval.sparse: true` (BM25) and `retrieval.dense: true` (embedding model `gemini-embedding-001` via `GOOGLE_API_KEY`, or override with another provider if needed).
     - `metadata_fields: ["doc_id", "page", "block_id", "table_id", "coordinates", "source_path"]`.
     - `return_context: true`, `return_citations: true`.
     - `citation_formatter: iso_690` (custom script if not native).
   - Include `source_folder` in metadata to track which SAF theme each paper belongs to (e.g., `1_SAF_from_algae_HTL_Process`).
   - Add the Gemini config block so assistants know where to point LightRAG:
     ```yaml
     llm:
       provider: google
       client: google-generativeai
       model: gemini-2.5-flash
       api_key_env: GOOGLE_API_KEY
       generation_config:
         temperature: 0.3
         top_p: 0.95
         max_output_tokens: 2048
     embeddings:
       provider: google
       client: google-generativeai
       model: models/gemini-embedding-001
       api_key_env: GOOGLE_API_KEY
     ```
   - Update any LightRAG scripts that instantiate the LLM or embedding client to import `google.generativeai as genai`, call `genai.configure(api_key=os.environ["GOOGLE_API_KEY"])`, and use `genai.GenerativeModel("gemini-2.5-flash")` or `genai.embed_content(model="models/gemini-embedding-001", ...)` respectively.
4. **Ingestion pipeline**
   - Implement `ingest_docling.py`:
     - Reads `pdf_manifest.csv`, loads corresponding Docling JSON, normalises coordinates, and stores chunk metadata (page/table/cell coordinates, DocTags path, source folder).
     - Inserts original sentence text for later quoting.
   - Log ingestion statistics (`evidence_logs/ingestion_summary.json`).
5. **Retrieval validation**
   - Run hybrid queries (exact + semantic). Example: `python query.py --question "algae biomass has a HHV" --mode hybrid`.
   - Confirm responses include `source`, `page`, `table_cell`, and `source_folder`; store results in `evidence_logs/retrieval_checks.md`.
6. **Exact quote support**
   - Configure `response_mode: extract` for quote retrieval and ensure metadata includes `source_folder` + `relative_path` for easy lookup.
   - Add a post-processing step (`scripts/extract_quote.py`) that highlights retrieved sentence and outputs ISO 690 citation stub plus SAF folder label.

## 4. Provenance & Evaluation Workflow
1. **Provenance storage**
   - Maintain `lightRAG_store/provenance.sqlite` capturing every query, retrieved chunk IDs, source paths (including SAF folder), and final responses.
   - Link chunk IDs back to Docling output via `source_path` + coordinates for reproducibility.
2. **Evaluation harness**
   - Use LightRAG `tools/eval.py` with metrics `factuality`, `groundedness`, `citation_precision`.
   - Checklist to cover each SAF domain (HTL process, H2 integration, TEA/LCA, etc.) ensuring coverage across folder structure; store evaluation JSON under `evidence_logs/eval_runs/`.
3. **Manual spot checks**
   - For each evaluation batch, manually open original PDFs (using the coordinates) to confirm accuracy; log the SAF folder and file path in `evidence_logs/manual_audit.md`.
4. **Reporting**
   - Generate periodic summaries: `python scripts/generate_summary.py --input evidence_logs/eval_runs/*.json --output evidence_logs/summary_{date}.md`, including breakdown by SAF folder to identify coverage gaps.

## 5. Optional GraphRAG Extension (For Global Numeric Synthesis)
- Setup GraphRAG in a separate virtualenv; reuse Docling outputs as the ingestion source.
- Configure DRIFT search to retain table cell metadata and output JSON provenance.
- Use for cross-document statistical statements while keeping LightRAG for interactive QA. Maintain folder metadata to track which SAF subset contributes to each global summary.

## 6. Operational Runbook
1. Drop new PDFs into the appropriate `research/1_SAF_from_algae_*` folder (or update manifest if already present).
2. Update `pdf_manifest.csv` (include SAF folder, DOI, file path).
3. Execute `run_docling_batch.sh` (logs per-file status + runtime, referencing SAF folder).
4. Run `ingest_docling.py` to update LightRAG index (handles upsert, tags with folder metadata).
5. Execute evaluation checklist; verify quotes and citations; ensure SAF folder metadata is present in outputs.
6. Export final responses or structured facts for manuscript drafting, keeping trace back to SAF folders.

## 7. Citation-Traceability Guardrails
- Never discard Docling coordinate metadata; store in chunk metadata and provenance logs along with SAF folder/path identifiers.
- For every final statement, capture: exact quote, Doc ID, SAF folder, page/table, Docling JSON path, retrieval timestamp.
- Use automated lint script (`scripts/traceability_check.py`) to ensure each answer has at least one valid provenance entry with folder path before accepting it.
- Archive Docling outputs and provenance logs together for reproducibility, maintaining original SAF directory structure references.

This plan keeps the entire pipeline local on the MacBook M3 while ensuring every semantic or exact match is backed by explicit coordinates, ISO 690-ready citations, and precise SAF folder locations within `/Users/renebuttgen/Paper_review_V3/research`.

## 8. Automation Checklist
- Create a fresh virtual environment (`uv venv .venv`) and activate it before running anything.
- Use `uv pip install -r requirements.txt` (plus the Gemini SDK) to keep dependency management consistent.
- Run `python -m compileall` or `ruff`/`flake8` as needed to enforce PEP 8, and enable `mypy` or `pyright` for type checking; ensure new Python modules include type annotations.
- Follow structured logging and docstring conventions so an AI assistant can audit output quickly.
- Before handing off, verify the `.env` is present, `settings.yaml` matches the snippet above, and a smoke test query succeeds end-to-end.

## 9. Pre-Handoff Deliverables
- Produce `requirements.txt` (or `pyproject.toml` + `uv.lock`) encapsulating Docling, LightRAG, `google-generativeai`, database drivers, and lint/type tools.
- Add `.env` and `.env.example` entries to `.gitignore`; commit `.env.example` with placeholder values so setup is deterministic.
- Populate `config/settings.yaml`, `docling_config.yaml`, and scaffold scripts (`ingest_docling.py`, `run_docling_batch.sh`, `extract_quote.py`, `traceability_check.py`) with module-level docstrings and type hints.
- Draft a `README.md` in `RAG_DOCLING_LIGHTRAG/` summarising folder layout, the Automation Checklist, and exact commands for ingestion/query smoke tests.
- Validate directory structure exists (empty folders committed via `.gitkeep`) so downstream automation does not fail on missing paths.
- Archive the latest `data/pdf_manifest.csv` and confirm at least one sample PDF resides in `data/pdf_raw/` for pilot runs.
