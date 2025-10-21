# LightRAG Cost-Reduction Rollout Plan

This plan walks a newcomer through implementing the chunking / cleaning strategy we discussed.  
Follow the sections in order; each one lists the files, commands, and validation steps involved.

---

## 0. Prerequisites

- Python environment: `RAG_DOCLING_LIGHTRAG/.venv` (activate before running scripts).
- Dependencies already installed in this repository (`pip install -r requirements.txt`).  
  Additional tools we will use:
  - `tiktoken` (already installed),
  - `scikit-learn` (present; required for TF‑IDF),
  - `beautifulsoup4` or `markdown-it-py` if we decide to parse Markdown instead of regex (optional but helpful).
- Existing Docling markdown outputs in `data/docling_out/**/*`.

---

## 1. Disable automatic gleaning (highest impact)

**Goal:** ensure each chunk is processed only once unless explicitly retried later.

1. Open `lightRAG_store/src/LightRAG_repo/lightrag/lightrag.py`.
2. Locate the `entity_extract_max_gleaning` field (around line 190).  
   - Default is `get_env_value("MAX_GLEANING", DEFAULT_MAX_GLEANING, int)` with `DEFAULT_MAX_GLEANING = 1`.
3. Update the default to `0`. Options:
   - Set `DEFAULT_MAX_GLEANING = 0` in `lightrag/constants.py`, *or*
   - Override when instantiating `LightRAG` (preferred—keeps upstream behavior untouched).
4. In `scripts/ingest_lightrag.py`, pass `entity_extract_max_gleaning=0` when creating `LightRAG`.  
   - We already added CLI flags earlier; ensure the default or CLI value is zero.
5. Re-run a small ingestion with `--limit 1` to confirm gleaning is off (logs should now show only one “extracted” line per chunk).

---

## 2. Document pre-cleaning & section tagging

**Goal:** strip low-value sections and flag narrative vs. technical sections before chunking.

### 2.1 Create a preprocessing script

Add a new script, e.g. `scripts/preprocess_sections.py`, that:

- Reads each markdown file under `data/docling_out/**`.
- Splits the document by headings **or** common PDF artefacts:
  - Detect Markdown headings (`#`, `##`, …), all-caps lines, dotted leader headings, and underlined text.
- Normalises heading titles (lowercase, strip punctuation).
- Tags sections with these starter sets:
  - `SKIP_SECTIONS = {"acknowledgements", "funding", "author contributions"}`
  - `BIG_CHUNK_SECTIONS = {"introduction"}`
  - `DETAIL_SECTIONS = {"abstract", "methods", "methodology", "results", "discussion", "conclusion"}`
  - Any heading not matched above defaults to detail handling.
- Special handling:
  - Headings containing `references` or `appendix`: keep the text but treat the whole section as **one** chunk (no overlap) so citations remain searchable without blowing up call counts.
- Writes cleaned / tagged output to `derived_docs/<doc_id>.json`. Example schema:
  ```json
  {
    "doc_id": "1-s2.0-S0016236122033129-main",
    "source_path": "data/docling_out/1-s2.0-S0016236122033129-main/1-s2.0-S0016236122033129-main.md",
    "sections": [
      {"heading": "Introduction", "tag": "big_chunk", "text": "..."},
      {"heading": "Methods", "tag": "detail", "text": "..."},
      {"heading": "References", "tag": "references", "text": "..."}
    ]
  }
  ```

Validation: run the script on a handful of docs and spot-check that references/appendices disappear.

Notes on oddball formatting:
- When parsing, treat uppercase lines (≥3 words) or lines ending with dotted leaders (`.....`) as potential headings.
- Strip leftover footers/headers by removing lines that repeat every page (compare first/last lines across pages).

### 2.2 Optional text normalisation

- Strip figure captions/tables if they start with `Figure`, `Table`, or are mostly numbers.
- Remove duplicate whitespace, convert smart quotes, etc.

---

## 3. TF‑IDF scoring for paragraph prioritisation

**Goal:** identify high-value paragraphs within retained sections using existing tooling.

### 3.1 Reuse the existing TF‑IDF pipeline

The repository already contains `scripts/build_tfidf_store.py`, which:
- Loads Docling chunk batches,
- Builds a `TfidfVectorizer`, and
- Saves metadata + vector matrix under `lightRAG_store/vector_store/`.

Steps:
1. Run `python scripts/build_tfidf_store.py` if you have not already.  
   This produces:
   - `vector_store/tfidf_vectorizer.joblib`
   - `vector_store/tfidf_matrix.joblib`
   - `vector_store/chunk_metadata.jsonl`
2. For our new pipeline, we do **not** need to embed with Gemini; the TF‑IDF matrix alone suffices.

### 3.2 Paragraph scoring workflow

Create a helper (e.g. `scripts/score_sections.py`) that:
- Loads the fitted `TfidfVectorizer` (from `vector_store/tfidf_vectorizer.joblib`).
- Tokenises each section’s text into paragraphs/sentences.
- Computes a score per paragraph (e.g., sum of squared TF‑IDF weights).
- Selection rule (baseline):
  - Mark every paragraph with its numeric score.
  - Keep the **top 3** paragraphs **and** any paragraph scoring ≥ the section’s 25th percentile.
  - If a section has fewer than 3 paragraphs, keep them all.
- Output schema (`scored_docs/<doc_id>.json`):
  ```json
  {
    "doc_id": "...",
    "sections": [
      {
        "heading": "Methods",
        "tag": "detail",
        "paragraphs": [
          {"text": "...", "score": 0.82, "keep": true},
          {"text": "...", "score": 0.11, "keep": false}
        ]
      }
    ]
  }
  ```
- Tuning guidance:
  - Monitor the fraction of paragraphs kept. If important info is missing, increase `top_k` to 5 and/or drop the percentile to 15%.
  - If too many low-value paragraphs survive, raise the percentile to 35% or cap `top_k` at 2.
  - Log both raw and kept counts so tuning decisions are data-driven.

Validation: print the number of paragraphs kept vs. skipped per section; ensure low-signal sections shrink dramatically.

---

## 4. Adaptive chunk generation

**Goal:** slice the filtered paragraphs into large or small chunks based on section tags.

### 4.1 Build a chunking utility

Implement a module (e.g. `scripts/adaptive_chunker.py`) that:
- Reads the JSON from step 2 or step 3.
- For each section:
  - If heading matches `BIG_CHUNK_SECTIONS`: join paragraphs, split into chunks of up to 3 000 tokens (`overlap = 0`).
  - If heading contains `references` or `appendix`: treat the section as a single chunk (`overlap = 0`).
  - Otherwise (detail/default): split into chunks of up to 1 200 tokens with `overlap = 50`.
- Output schema (`adaptive_chunks/<doc_id>.json`):
  ```json
  {
    "doc_id": "...",
    "chunks": [
      {
        "chunk_id": "chunk-597b0883...",
        "content": "...",
        "section_heading": "Methods",
        "section_tag": "detail",
        "token_count": 1185,
        "order": 17
      }
    ],
    "stats": {
      "tokens_before": 123456,
      "tokens_after": 67890,
      "chunks_before": 915,
      "chunks_after": 540
    }
  }
  ```

Validation: run for a single paper and compare counts against the raw chunk count (expect 30–50 % reduction).

### 4.2 Hook into LightRAG ingestion

Two options:

1. **Pre-generated chunks:**  
   - Read `adaptive_chunks/<doc_id>.json`.
   - Extract chunk contents and call `LightRAG.ainsert_custom_chunks(full_text, text_chunks, doc_id)` where `text_chunks` is a list of strings in order.
   - Ensure you also populate `rag_storage/text_chunks.json` with entries `{chunk_id, content, full_doc_id, chunk_order_index}` so downstream queries work.
   - Update `scripts/ingest_lightrag.py` to check for an adaptive file before falling back to default chunking.

2. **Custom chunking function:**  
   - Define `adaptive_chunking_func(tokenizer, content, ...)` that loads `adaptive_chunks/<doc_id>.json` and returns a list of dictionaries:
     ```python
     [
       {
         "tokens": chunk["token_count"],
         "content": chunk["content"],
         "chunk_order_index": chunk["order"]
       }
       for chunk in chunks
     ]
     ```
   - Pass it to `LightRAG(..., chunking_func=adaptive_chunking_func)`. Log a warning and fall back to default chunking when no adaptive file is found.

Option 1 is simpler for experimentation; Option 2 integrates more tightly with LightRAG’s pipeline.

---

## 5. Prompt trimming

While touching the ingestion script, shorten the extraction prompt template:

- Review `lightRAG_store/src/LightRAG_repo/lightrag/prompt.py` and remove redundant examples or excessive instruction wording in `entity_extraction_*` entries.
- Keep only the **first two** examples to preserve format guidance while trimming prompt length.
- Use `tiktoken` to ensure the combined system+user prompt stays under ~500 tokens (e.g., `len(tokenizer.encode(prompt))`).
- Regression guard: run extraction on a known document and compare entity/relationship counts. If they drop by more than ~5%, revisit the prompt edits.

---

## 6. Re-ingest & validate

1. Clean previous state (`rag_storage/*`) or start with a fresh working directory.
2. Activate the virtualenv, set `entity_extract_max_gleaning=0`, and run:
   ```
   python scripts/ingest_lightrag.py --limit 1 --chunk-size 1200 --chunk-overlap 50
   ```
   (The CLI chunk arguments are present but will be overridden by the adaptive chunker if Option 2 is used; in Option 1 they still apply to any remaining default chunking.)
3. Verify logs: fewer “Chunk … extracted” lines than before and no gleaning messages.
4. Compare the number of LLM calls (from logs or API usage) against the previous baseline.
5. Inspect a few entity/relationship outputs to ensure quality has not regressed.
6. Run `scripts/report_chunk_counts.py` before and after adoption to quantify chunk reduction. Document the old vs. new averages.
7. Estimate cost per document (chunk count × per-call cost) and ensure you’re trending toward ≥40 % savings relative to the 20 ¢ baseline.
8. Spot-check 2–3 documents manually to confirm key entities/relations are still present (qualitative recall check).

---

## 7. Optional follow-ups

- Add unit-style tests for the preprocessor and chunker (e.g., confirm sections are tagged correctly).  
- Expose the skip / narrative / detail section lists via configuration so you can tweak without code edits.
- Add CLI switches to replay the original behavior for comparison.
- Automate chunk-count and API-usage tracking so regressions are caught quickly.

---

By following this plan, someone new to the codebase can reproduce the cost-saving strategy step-by-step: gleaning is disabled, low-value text is stripped, high-value paragraphs are prioritised via TF‑IDF, and the remaining content is chunked adaptively for fewer API calls while preserving important detail. Feel free to ask for concrete implementation snippets once you’re ready to move from planning to coding.
