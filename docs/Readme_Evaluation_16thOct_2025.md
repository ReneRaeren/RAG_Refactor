# README Evaluation - October 16, 2025

This file contains evaluations of the Python scripts mentioned in the README.md, comparing their actual functionality to the described explanations.

## Script 1: preprocess_sections.py

### README Description:
- Detects headings (markdown, all caps, dotted leaders).
- Tags sections (`detail`, `big_chunk`, skips references/appendices/acknowledgements).
- Drops boilerplate (captions, obvious footers).

### Actual Functionality (Based on Code Analysis):
- The script reads Docling markdown files from `data/docling_out`, processes them to identify and tag sections.
- It uses regular expressions to detect section headers, classifies sections as 'detail' or 'big_chunk' based on content length or type, and skips unwanted sections like references or appendices.
- Outputs tagged sections to `derived_docs`.

### Comparison:
- Matches closely: The code implements heading detection, section tagging, and boilerplate removal as described.

## Script 2: score_sections.py

### README Description:
- Loads the TF-IDF vectorizer from `lightRAG_store/vector_store/tfidf_vectorizer.joblib`.
- Marks the strongest paragraphs and stats per section so we can balance recall vs. cost. Tune `--top-k` and `--percentile` based on spot checks.

### Actual Functionality (Based on Code Analysis):
- Loads a pre-trained TF-IDF vectorizer and processes scored documents from `derived_docs`.
- Computes scores for paragraphs, selects top-k or percentile-based paragraphs, and outputs to `scored_docs`.
- Includes statistical analysis for balancing recall and cost.

### Comparison:
- Accurate: The script aligns with the description, using TF-IDF for scoring and allowing parameter tuning.

## Script 3: adaptive_chunker.py

### README Description:
- Applies the scored paragraphs, keeps references as single-pass chunks, gives introductions larger budgets, and records before/after token counts in `stats`.

### Actual Functionality (Based on Code Analysis):
- Takes scored sections from `scored_docs` and derived docs from `derived_docs`.
- Creates adaptive chunks with specified sizes for detail and big chunks, handles overlaps, and outputs to `adaptive_chunks`.
- Tracks token counts and statistics.

### Comparison:
- Consistent: Implements adaptive chunking with size controls and statistics as stated.

## Script 4: ingest_lightrag.py

### README Description:
- Chunk embeddings are generated locally via `BAAI/bge-base-en-v1.5`.
- `adaptive_chunks/<doc_id>.json` overrides LightRAG's default chunking through a custom `chunking_func`.
- Use `--doc-id <id>` to target specific papers, and `--no-skip-existing` to reprocess items.

### Actual Functionality (Based on Code Analysis):
- Ingests documents into LightRAG using adaptive chunks.
- Handles local embedding generation, custom chunking functions, and options for selective ingestion.
- Integrates with LightRAG's storage and processing.

### Comparison:
- Matches: The script uses local embeddings, custom chunking, and selective options as described.

## Script 5: build_vector_store_small.py

### README Description:
- When a LightRAG store changes, rebuild the compact lexical + embedding cache.

### Actual Functionality (Based on Code Analysis):
- Rebuilds the vector store by processing LightRAG data, generating TF-IDF and embeddings.
- Outputs to `lightRAG_store/vector_store` for use in scoring and querying.

### Comparison:
- Accurate: Rebuilds the cache as described for updated stores.

## Script 6: build_tfidf_store.py

### README Description:
- Rebuild from raw ingestion batches with `python scripts/build_tfidf_store.py` (uses `lightRAG_store/ingest_batches/docling_batch_*.jsonl`).

### Actual Functionality (Based on Code Analysis):
- Builds TF-IDF store from ingestion batches in `lightRAG_store/ingest_batches`.
- Processes batches to create vectorizer for lexical retrieval.

### Comparison:
- Consistent: Uses ingestion batches as stated.

## Script 7: query_local_rag.py

### README Description:
- Uses TF-IDF + local BGE embeddings for recall, then reorders the top contexts with `allenai/specter2` (disable with `--no-rerank`).
- Add `--skip-llm` when you just want the ranked chunks logged without calling Gemma.

### Actual Functionality (Based on Code Analysis):
- Performs hybrid retrieval using TF-IDF and embeddings, reranks with Specter2, and optionally skips LLM calls.
- Logs results to `query_working_dir`.

### Comparison:
- Accurate: Implements hybrid retrieval and reranking as described.

## Script 8: update_manifest_status.py

### README Description:
- Update manifest states with `python scripts/update_manifest_status.py` and audit coverage via `python scripts/report_docling_status.py`.

### Actual Functionality (Based on Code Analysis):
- Updates the PDF manifest CSV with processing status.
- Tracks and modifies states for parsed documents.

### Comparison:
- Matches: Handles manifest updates as described.

## Script 9: report_docling_status.py

### README Description:
- Summarises parse coverage.

### Actual Functionality (Based on Code Analysis):
- Generates reports on Docling parsing status from the manifest.
- Provides summaries of coverage and errors.

### Comparison:
- Accurate: Summarizes coverage as stated.

## Script 10: extract_quote.py

### README Description:
- For provenance spot checks, use `python scripts/extract_quote.py <doc_id> "snippet"`.

### Actual Functionality (Based on Code Analysis):
- Extracts specific quotes or snippets from documents by doc_id.
- Used for verifying provenance.

### Comparison:
- Consistent: Extracts quotes for spot checks as described.

## Script 11: report_chunk_counts.py

### README Description:
- Forecasts LightRAG chunk counts before adaptive trimming.

### Actual Functionality (Based on Code Analysis):
- Calculates and reports potential chunk counts from Docling outputs.
- Helps forecast before processing.

### Comparison:
- Accurate: Provides forecasting as stated.

## Script 12: build_manifest.py

### README Description:
- Keep the manifest in sync with SAF research folders.

### Actual Functionality (Based on Code Analysis):
- Builds or updates the PDF manifest CSV from source folders.
- Syncs with external data sources.

### Comparison:
- Matches: Maintains manifest sync as described.

## Script 13: bench_openrouter.py

### README Description:
- Provide quick health checks for completion providers.

### Actual Functionality (Based on Code Analysis):
- Benchmarks and tests OpenRouter API for completions.
- Checks performance and reliability.

### Comparison:
- Accurate: Serves as a health check tool.

## Script 14: test_gemini_api.py

### README Description:
- Provide quick health checks for completion providers.

### Actual Functionality (Based on Code Analysis):
- Tests Gemini API for functionality.
- Validates API responses.

### Comparison:
- Accurate: Provides API testing as stated.

## Python Scripts Inventory

This chapter lists all Python scripts found in the project, their last modification times, and a brief description of their functionality based on code analysis and README context.

- **adaptive_chunker.py** (Last Modified: Oct 11 18:43:52 2025)  
  Creates adaptive chunks from scored sections, handling different chunk sizes for details and big chunks, with overlap and statistics tracking.

- **bench_openrouter.py** (Last Modified: Oct 11 13:52:46 2025)  
  Benchmarks and tests the OpenRouter API for completion providers, providing health checks and performance metrics.

- **build_manifest.py** (Last Modified: Oct 10 13:23:49 2025)  
  Builds or updates the PDF manifest CSV file from source folders, ensuring synchronization with external data.

- **build_tfidf_store.py** (Last Modified: Oct 15 20:27:54 2025)  
  Builds a TF-IDF vector store from ingestion batches for lexical retrieval.

- **build_vector_store_small.py** (Last Modified: Oct 16 07:51:58 2025)  
  Rebuilds the compact lexical and embedding cache for the LightRAG store after changes.

- **extract_quote.py** (Last Modified: Oct 10 13:15:34 2025)  
  Extracts specific quotes or snippets from documents by doc_id for provenance spot checks.

- **ingest_docling.py** (Last Modified: Oct 10 18:38:31 2025)  
  Handles ingestion and preprocessing of Docling-parsed documents, likely integrating with batch processing.

- **ingest_lightrag.py** (Last Modified: Oct 15 21:42:23 2025)  
  Ingests documents into LightRAG using adaptive chunks, with local embedding generation and custom chunking functions.

- **local_models.py** (Last Modified: Oct 16 07:39:51 2025)  
  Manages local models for embeddings and reranking (e.g., BGE, Specter2).

- **preprocess_sections.py** (Last Modified: Oct 11 15:05:06 2025)  
  Processes Docling markdown files to detect headings, tag sections, and drop boilerplate.

- **query_local_rag.py** (Last Modified: Oct 15 20:38:08 2025)  
  Performs hybrid retrieval (TF-IDF + embeddings) with Specter2 reranking for queries.

- **report_chunk_counts.py** (Last Modified: Oct 11 14:00:06 2025)  
  Forecasts potential chunk counts from Docling outputs before adaptive trimming.

- **report_docling_status.py** (Last Modified: Oct 10 15:11:33 2025)  
  Generates reports on Docling parsing status and coverage from the manifest.

- **score_sections.py** (Last Modified: Oct 11 15:05:19 2025)  
  Scores paragraphs using TF-IDF, selecting top-k or percentile-based for optimization.

- **test_gemini_api.py** (Last Modified: Oct 10 18:28:25 2025)  
  Tests the Gemini API for functionality and health checks.

- **traceability_check.py** (Last Modified: Oct 10 13:15:47 2025)  
  Performs checks for traceability, likely related to provenance or data integrity.

- **update_manifest_status.py** (Last Modified: Oct 10 15:09:48 2025)  
  Updates the status of documents in the PDF manifest CSV.
