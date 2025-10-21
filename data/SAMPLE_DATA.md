# Sample Data

This lightweight copy includes 3 representative papers for development and testing.

## Included Papers

### 1. Wandelt_2025 (Small Paper)
- **Size:** ~196 KB
- **Purpose:** Quick ingestion testing, fast iteration
- **Characteristics:** Short paper, minimal tables
- **Doc ID:** `Wandelt_2025`
- **Files:**
  - `data/docling_out/Wandelt_2025/` - Docling JSON, markdown, doctags
  - `derived_docs/Wandelt_2025.json` - Preprocessed sections
  - `scored_docs/Wandelt_2025.json` - TF-IDF scored paragraphs
  - `adaptive_chunks/Wandelt_2025.json` - Final chunk definitions

### 2. 1-s2.0-S2213343717304542-main (Medium Paper)
- **Size:** ~7.8 MB
- **Purpose:** Typical research paper use case
- **Characteristics:** Standard length, moderate complexity
- **Doc ID:** `1-s2.0-S2213343717304542-main`
- **Files:**
  - `data/docling_out/1-s2.0-S2213343717304542-main/`
  - `derived_docs/1-s2.0-S2213343717304542-main.json`
  - `scored_docs/1-s2.0-S2213343717304542-main.json`
  - `adaptive_chunks/1-s2.0-S2213343717304542-main.json`

### 3. Amhamed_2024_SAFE_Simulations (Large Paper with Tables)
- **Size:** ~43 MB
- **Purpose:** Complex document parsing, table extraction testing
- **Characteristics:** Long paper (40+ pages), multiple tables, complex layout
- **Doc ID:** `Amhamed_2024_SAFE_Simulations`
- **Files:**
  - `data/docling_out/Amhamed_2024_SAFE_Simulations/`
  - `derived_docs/Amhamed_2024_SAFE_Simulations.json`
  - `scored_docs/Amhamed_2024_SAFE_Simulations.json`
  - `adaptive_chunks/Amhamed_2024_SAFE_Simulations.json`

## Testing Workflow

Test the full pipeline with sample papers:

```bash
# 1. Parse a new PDF (requires PDF file)
python scripts/parse_pdf.py path/to/paper.pdf --doc-id test_paper

# 2. Preprocess into sections
python scripts/preprocess_sections.py --doc-root data/docling_out --output-dir derived_docs --limit 1

# 3. Score paragraphs with TF-IDF
python scripts/score_sections.py --derived-dir derived_docs --output-dir scored_docs --top-k 2

# 4. Generate adaptive chunks
python scripts/adaptive_chunker.py --derived-dir derived_docs --scored-dir scored_docs --output-dir adaptive_chunks

# 5. Ingest into LightRAG
python scripts/ingest_lightrag.py --adaptive-dir adaptive_chunks --doc-id test_paper

# 6. Query the system
python scripts/query_local_rag.py "What are the main findings?" --top-k 5
```

## Rebuilding Vector Store

The minimal vector store includes only TF-IDF vectorizer and metadata. To rebuild with embeddings:

```bash
# Rebuild from scratch (requires model download)
python scripts/build_vector_store_small.py \
    --working-dir demo_storage \
    --output-dir lightRAG_store/vector_store
```

## Full Dataset

This lightweight copy contains only 3 sample papers (~50 MB).  
The full dataset includes 147 papers (~12.7 GB) and is available separately.

For production use, contact the maintainer for access to the complete dataset.
