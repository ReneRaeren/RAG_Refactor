# Script Overview for RAG_DOCLING_LIGHTRAG

This document provides a brief overview of all scripts in the `/scripts/` directory, including their purpose and whether they are actively used in the main workflow or considered legacy/utility scripts. Based on the README.md, active scripts are those directly involved in the end-to-end flow (parsing, preprocessing, ingestion, querying, and updates). Others are categorized as utility or legacy if not referenced in the primary workflow.

## Active Scripts (Core Workflow)

- **adaptive_chunker.py**: Generates adaptive chunk definitions from scored sections, applying token limits and overlaps for LightRAG ingestion. Actively used in preprocessing stack. Generates files in `adaptive_chunks/`.
- **ingest_lightrag.py**: Ingests Docling outputs into LightRAG using local embeddings and optional KG extraction. Actively used for core ingestion. Updates LightRAG KV stores (e.g., in `rag_storage/`).
- **parse_pdf.py**: Parses PDFs into Docling-compatible artifacts with MinerU fallback. Actively used in parsing phase. Generates files in `data/docling_out/<doc_id>/`.
- **preprocess_sections.py**: Preprocesses Docling markdown into structured sections for chunking. Actively used in preprocessing stack. Generates files in `derived_docs/`.
- **query_local_rag.py**: Performs hybrid TF-IDF + embedding queries with reranking and LLM summarization. Actively used for retrieval and querying. Generates logs in `query_working_dir/`.
- **score_sections.py**: Scores preprocessed sections with TF-IDF to select relevant paragraphs. Actively used in preprocessing stack. Generates files in `scored_docs/`.
- **update_vector_store_incremental.py**: Orchestrates incremental updates to vector store (metadata, TF-IDF, embeddings). Actively used for incremental ingestion. Updates files in `lightRAG_store/vector_store/`.

## Utility Scripts (Support/Maintenance)

- **bench_openrouter.py**: Benchmarks OpenRouter models for latency and quality. Utility for testing model performance. Generates logs in `bench_outputs/`.
- **build_manifest.py**: Generates PDF manifest from research folders. Utility for manifest management. Generates files in `data/pdf_manifest.csv`.
- **build_tfidf_store.py**: Builds TF-IDF vector store from ingestion batches. Utility for initial store setup. Generates files in `lightRAG_store/vector_store/`.
- **build_vector_store_small.py**: Builds lightweight TF-IDF + embedding store from LightRAG working directory. Utility for testing store creation. Generates files in `lightRAG_store/vector_store/`.
- **diversify_rag_results.py**: Diversifies RAG results using pyversity for MMR-based selection. Utility for result enhancement. Generates files in `*_diversified.md`.
- **enrich_chunk_metadata.py**: Merges bibliographic metadata into chunk metadata. Utility for metadata enrichment. Updates files in `lightRAG_store/vector_store/`.
- **enrich_doctags_metadata.py**: Enriches doctags with Crossref metadata. Utility for bibliographic enrichment. Updates files in `data/docling_out/<doc_id>/`.
- **extract_quote.py**: Extracts quotes from Docling JSON with provenance. Utility for quote extraction. Outputs JSON results.
- **extract_tables.py**: Extracts structured tables from Docling JSON. Utility for table processing. Generates files in `*_tables.json`.
- **ingest_docling.py**: Transforms Docling outputs into LightRAG payloads. Utility for payload preparation. Generates files in `lightRAG_store/ingest_batches/` and `evidence_logs/`.
- **local_models.py**: Shared helpers for local embedding/reranking models. Utility for model management. No standard file generation.
- **parser_utils.py**: Helpers for PDF parsing with Docling/MinerU. Utility for parsing support. No standard file generation.
- **report_chunk_counts.py**: Estimates chunk counts per document. Utility for forecasting. Outputs console reports.
- **report_docling_status.py**: Summarizes Docling parse coverage. Utility for status reporting. Outputs console reports.
- **run_docling_batch.sh**: Batch runner for Docling parses. Utility shell script for batch processing. Generates files in `data/docling_out/` (via parse_pdf.py).
- **test_gemini_api.py**: Tests Gemini API for text and embeddings. Utility for API validation. Outputs console results.
- **traceability_check.py**: Validates provenance in answers. Utility for quality checks. Outputs console reports.
- **update_chunk_metadata.py**: Appends chunk metadata for new documents. Utility for metadata updates. Updates files in `lightRAG_store/vector_store/`.
- **update_embeddings_incremental.py**: Appends embeddings for new chunks. Utility for embedding updates. Updates files in `lightRAG_store/vector_store/`.
- **update_manifest_status.py**: Updates manifest with Docling status. Utility for status tracking. Updates files in `data/pdf_manifest.csv`.
- **update_tfidf_incremental.py**: Appends TF-IDF rows for new chunks. Utility for TF-IDF updates. Updates files in `lightRAG_store/vector_store/`.
- **vector_store_incremental_utils.py**: Shared helpers for incremental updates. Utility for update support. No standard file generation.

## Notes
- Active scripts are those explicitly mentioned in the README's end-to-end flow.
- Utility scripts provide supporting functions but are not part of the primary workflow.
- No scripts appear legacy (all have clear purposes, and none are marked as deprecated in the README).
- This overview is based on script contents and cross-referenced with README.md descriptions.
