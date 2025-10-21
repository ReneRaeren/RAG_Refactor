# Testing Guide

## Overview

This guide provides comprehensive testing procedures for the RAG_DOCLING_LIGHTRAG system using the included sample papers.

## Sample Papers

Three papers are included for testing different scenarios:

1. **Wandelt_2025** - Small paper (196 KB)
   - Fast iteration and basic functionality testing
2. **1-s2.0-S2213343717304542-main** - Medium paper (7.8 MB)
   - Typical research paper workflow
3. **Amhamed_2024_SAFE_Simulations** - Large paper (43 MB)
   - Complex layouts, table extraction

See `data/SAMPLE_DATA.md` for complete details.

## Prerequisites

### Environment Setup

```bash
# 1. Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure environment
cp .env.example .env
# Edit .env and add your GOOGLE_API_KEY

# 4. Verify installation
python -c "import docling, lightrag, sentence_transformers; print('✓ All imports successful')"
```

### Model Downloads

First run will download embedding models (~500 MB):
- `BAAI/bge-base-en-v1.5` (768-dim, ~430 MB)
- `allenai/specter2` (~150 MB)

## Testing by Component

### 1. PDF Parsing

#### Test: Parse Sample PDF

**Note:** Sample papers are already parsed. To test parsing, you need a new PDF.

```bash
# Parse a new PDF
python scripts/parse_pdf.py /path/to/paper.pdf --doc-id test_paper

# Expected output:
# - data/docling_out/test_paper/test_paper.json
# - data/docling_out/test_paper/test_paper.md
# - data/docling_out/test_paper/test_paper.doctags
```

**Validation:**
```bash
# Check output exists
ls -lh data/docling_out/test_paper/

# Inspect markdown
head -50 data/docling_out/test_paper/test_paper.md

# Verify JSON structure
python -c "import json; print(json.load(open('data/docling_out/test_paper/test_paper.json'))['metadata'])"
```

**Fallback Test:**
```bash
# Force MinerU parser
python scripts/parse_pdf.py /path/to/paper.pdf --doc-id test_paper_mineru --parser mineru
```

### 2. Preprocessing Stack

#### Test: Section Tagging

```bash
# Preprocess existing samples (already done)
python scripts/preprocess_sections.py \
    --doc-root data/docling_out \
    --output-dir derived_docs \
    --limit 1

# Check output
cat derived_docs/Wandelt_2025.json | python -m json.tool | head -30
```

**Expected structure:**
```json
{
  "doc_id": "Wandelt_2025",
  "sections": [
    {
      "tag": "detail",
      "heading": "Introduction",
      "paragraphs": ["..."]
    }
  ]
}
```

**Validation:**
```bash
# Count sections
python -c "import json; data=json.load(open('derived_docs/Wandelt_2025.json')); print(f'Sections: {len(data[\"sections\"])}')"

# Check section tags
python -c "import json; data=json.load(open('derived_docs/Wandelt_2025.json')); tags=[s['tag'] for s in data['sections']]; print(f'Tags: {set(tags)}')"
```

#### Test: Paragraph Scoring

```bash
# Score paragraphs (requires TF-IDF vectorizer)
python scripts/score_sections.py \
    --derived-dir derived_docs \
    --output-dir scored_docs \
    --top-k 2 \
    --percentile 40

# Inspect scores
cat scored_docs/Wandelt_2025.json | python -m json.tool | grep -A5 "scores"
```

**Validation:**
```bash
# Check kept/dropped paragraph counts
python -c "
import json
data = json.load(open('scored_docs/Wandelt_2025.json'))
for sec in data['sections']:
    kept = sum(1 for p in sec['paragraphs'] if p.get('keep'))
    total = len(sec['paragraphs'])
    print(f'{sec[\"heading\"]}: kept {kept}/{total}')
"
```

#### Test: Adaptive Chunking

```bash
# Generate chunks
python scripts/adaptive_chunker.py \
    --derived-dir derived_docs \
    --scored-dir scored_docs \
    --output-dir adaptive_chunks \
    --detail-chunk-size 1600

# Inspect chunks
cat adaptive_chunks/Wandelt_2025.json | python -m json.tool | head -50
```

**Validation:**
```bash
# Check token reduction
python -c "
import json
data = json.load(open('adaptive_chunks/Wandelt_2025.json'))
print(f'Chunks: {len(data[\"chunks\"])}')
print(f'Token reduction: {data[\"stats\"][\"reduction_percent\"]:.1f}%')
print(f'Before: {data[\"stats\"][\"total_tokens_before\"]:,} tokens')
print(f'After: {data[\"stats\"][\"total_tokens_after\"]:,} tokens')
"
```

### 3. Vector Store Management

#### Test: Build TF-IDF Store

```bash
# Build from sample papers (minimal)
python scripts/build_vector_store_small.py \
    --working-dir demo_storage \
    --output-dir lightRAG_store/vector_store

# Check outputs
ls -lh lightRAG_store/vector_store/
```

**Expected files:**
- `tfidf_vectorizer.joblib` (~2 MB)
- `tfidf_matrix.joblib` (~5-10 MB)
- `chunk_metadata.jsonl` (text file)
- `embeddings.npy` (~5-10 MB, if generated)
- `embedding_norms.npy`

**Validation:**
```bash
# Check vectorizer
python -c "
import joblib
vec = joblib.load('lightRAG_store/vector_store/tfidf_vectorizer.joblib')
print(f'Vocabulary size: {len(vec.vocabulary_):,}')
print(f'IDF range: {vec.idf_.min():.2f} - {vec.idf_.max():.2f}')
"

# Check metadata
wc -l lightRAG_store/vector_store/chunk_metadata.jsonl
```

#### Test: Incremental Updates

```bash
# After ingesting new paper, update vector store
python scripts/update_vector_store_incremental.py \
    --doc-id test_paper \
    --manifest logs/incremental_ingest/test.json
```

### 4. LightRAG Ingestion

#### Test: Ingest Sample Paper

```bash
# Ingest one paper (no KG extraction)
python scripts/ingest_lightrag.py \
    --adaptive-dir adaptive_chunks \
    --doc-id Wandelt_2025 \
    --max-gleaning 0 \
    --no-skip-existing

# Check output
ls -lh demo_storage/
```

**Expected files:**
- `kv_store_text_chunks.json`
- `kv_store_doc_status.json`
- `vdb_chunks.json`

**Validation:**
```bash
# Check ingestion status
python -c "
import json
status = json.load(open('demo_storage/kv_store_doc_status.json'))
for doc_id, info in status.items():
    print(f'{doc_id}: {info.get(\"status\")} - {len(info.get(\"chunks_list\", []))} chunks')
"

# Check chunks
python -c "
import json
chunks = json.load(open('demo_storage/kv_store_text_chunks.json'))
print(f'Total chunks: {len(chunks)}')
# Show first chunk
first = list(chunks.values())[0]
print(f'Sample chunk fields: {list(first.keys())}')
"
```

#### Test: Knowledge Graph Extraction (Optional)

```bash
# Enable KG extraction (requires API key and quota)
ENABLE_KG=true python scripts/ingest_lightrag.py \
    --adaptive-dir adaptive_chunks \
    --doc-id Wandelt_2025 \
    --max-gleaning 1 \
    --no-skip-existing

# Check KG files
ls -lh demo_storage/kv_store_full_entities.json demo_storage/kv_store_full_relations.json
```

### 5. Query System

#### Test: Basic Query (No LLM)

```bash
# Query without LLM summarization
python scripts/query_local_rag.py \
    "What are the main findings?" \
    --top-k 5 \
    --skip-llm
```

**Expected output:**
- Console: Top 5 chunks with scores
- File: `query_working_dir/query_TIMESTAMP_prose.md`
- File: `query_working_dir/query_TIMESTAMP_tables.md`

**Validation:**
```bash
# Check query log
ls -lt query_working_dir/query_*.md | head -2

# Inspect results
head -100 query_working_dir/query_*_prose.md
```

#### Test: Full Query with LLM

```bash
# Query with Gemini summarization (requires API key)
python scripts/query_local_rag.py \
    "What are the main findings about hydrothermal liquefaction?" \
    --top-k 10 \
    --semantic-weight 0.5
```

**Expected:** Summary in console + detailed logs in `query_working_dir/`

#### Test: Filtered Query

```bash
# Query specific document
python scripts/query_local_rag.py \
    "What are the simulation results?" \
    --filter-doc-id Amhamed_2024_SAFE_Simulations \
    --top-k 5 \
    --skip-llm
```

#### Test: Table-Focused Query

```bash
# Query for elemental analysis
python scripts/query_local_rag.py \
    "What is the elemental composition (C, H, N, O, S) of the biocrude?" \
    --top-k 15 \
    --top-k-tables 10 \
    --skip-llm
```

**Validation:**
```bash
# Check table chunks
grep -A5 "table_head_boost\|table_keyword_boost" query_working_dir/query_*_tables.md | head -30
```

### 6. Integration Tests

#### Full Pipeline Test

```bash
#!/bin/bash
# Test complete workflow with new paper

DOC_ID="integration_test"
PDF_PATH="/path/to/test.pdf"

echo "1. Parse PDF..."
python scripts/parse_pdf.py "$PDF_PATH" --doc-id "$DOC_ID"

echo "2. Preprocess..."
python scripts/preprocess_sections.py \
    --doc-root data/docling_out \
    --output-dir derived_docs \
    --doc-id "$DOC_ID"

echo "3. Score paragraphs..."
python scripts/score_sections.py \
    --derived-dir derived_docs \
    --output-dir scored_docs \
    --top-k 2

echo "4. Generate chunks..."
python scripts/adaptive_chunker.py \
    --derived-dir derived_docs \
    --scored-dir scored_docs \
    --output-dir adaptive_chunks

echo "5. Ingest..."
python scripts/ingest_lightrag.py \
    --adaptive-dir adaptive_chunks \
    --doc-id "$DOC_ID"

echo "6. Update vector store..."
python scripts/update_vector_store_incremental.py --doc-id "$DOC_ID"

echo "7. Query..."
python scripts/query_local_rag.py \
    "Summarize the main findings" \
    --filter-doc-id "$DOC_ID" \
    --top-k 5

echo "✓ Integration test complete!"
```

## Performance Benchmarks

### Expected Timing (on typical hardware)

| Operation | Small Paper | Medium Paper | Large Paper |
|-----------|-------------|--------------|-------------|
| Parse PDF | 5-10s | 20-30s | 60-120s |
| Preprocess | 1-2s | 3-5s | 10-15s |
| Score | 0.5s | 1s | 2-3s |
| Chunk | 0.5s | 1s | 2s |
| Ingest (no KG) | 10-20s | 30-60s | 120-180s |
| Query (no LLM) | 0.5-1s | 1-2s | 2-3s |
| Query (with LLM) | 3-5s | 5-8s | 8-12s |

### Memory Usage

| Component | Typical RAM |
|-----------|-------------|
| Docling parse | 500-1000 MB |
| TF-IDF vectorizer | 200-500 MB |
| BGE embeddings | 1-2 GB |
| Specter2 rerank | 500 MB - 1 GB |
| LightRAG ingestion | 500 MB - 1 GB |

## Common Issues & Solutions

### Issue: Import Error

```
ModuleNotFoundError: No module named 'docling'
```

**Solution:**
```bash
pip install -r requirements.txt
# Verify
python -c "import docling; print(docling.__version__)"
```

### Issue: API Key Missing

```
RuntimeError: GOOGLE_API_KEY missing
```

**Solution:**
```bash
# Add to .env
echo "GOOGLE_API_KEY=your-actual-key" >> .env
# Or export temporarily
export GOOGLE_API_KEY="your-key"
```

### Issue: Model Download Fails

```
HTTPError: 404 Client Error
```

**Solution:**
```bash
# Manual download
python -c "
from sentence_transformers import SentenceTransformer
model = SentenceTransformer('BAAI/bge-base-en-v1.5')
print('✓ Model downloaded successfully')
"
```

### Issue: TF-IDF Vectorizer Not Found

```
FileNotFoundError: lightRAG_store/vector_store/tfidf_vectorizer.joblib
```

**Solution:**
```bash
# Build vector store first
python scripts/build_vector_store_small.py \
    --working-dir demo_storage \
    --output-dir lightRAG_store/vector_store
```

### Issue: Query Returns No Results

```
WARNING: No results found for doc_id filter
```

**Solution:**
```bash
# Check ingested documents
python -c "
import json
status = json.load(open('demo_storage/kv_store_doc_status.json'))
print('Ingested docs:', list(status.keys()))
"

# Use correct doc_id
python scripts/query_local_rag.py "query" --filter-doc-id Wandelt_2025
```

### Issue: Slow Ingestion

**Solution:**
```bash
# Disable KG extraction
export ENABLE_KG=false

# Reduce batch size
export LOCAL_EMBED_BATCH_SIZE=4

# Increase timeout
export EMBEDDING_TIMEOUT=240
```

## Regression Testing

### Automated Test Suite

Create `tests/test_pipeline.py`:

```python
import subprocess
import json
from pathlib import Path

def test_parse_exists():
    """Check that sample papers have docling outputs"""
    samples = ["Wandelt_2025", "1-s2.0-S2213343717304542-main", "Amhamed_2024_SAFE_Simulations"]
    for sample in samples:
        path = Path(f"data/docling_out/{sample}/{sample}.json")
        assert path.exists(), f"Missing: {path}"

def test_preprocessing_complete():
    """Check preprocessing outputs exist"""
    samples = ["Wandelt_2025"]
    for sample in samples:
        assert Path(f"derived_docs/{sample}.json").exists()
        assert Path(f"scored_docs/{sample}.json").exists()
        assert Path(f"adaptive_chunks/{sample}.json").exists()

def test_vector_store_exists():
    """Check vector store artifacts"""
    assert Path("lightRAG_store/vector_store/tfidf_vectorizer.joblib").exists()
    assert Path("lightRAG_store/vector_store/chunk_metadata.jsonl").exists()

def test_query_no_llm():
    """Test query without LLM"""
    result = subprocess.run([
        "python", "scripts/query_local_rag.py",
        "test query",
        "--skip-llm",
        "--top-k", "3"
    ], capture_output=True, text=True)
    assert result.returncode == 0, f"Query failed: {result.stderr}"
    assert "Top prose chunks" in result.stdout

if __name__ == "__main__":
    test_parse_exists()
    test_preprocessing_complete()
    test_vector_store_exists()
    test_query_no_llm()
    print("✓ All tests passed!")
```

Run tests:
```bash
python tests/test_pipeline.py
```

## Validation Checklist

Before committing changes or deploying:

- [ ] All sample papers parse successfully
- [ ] Preprocessing generates expected JSON structure
- [ ] TF-IDF vectorizer loads without errors
- [ ] Embedding models download correctly
- [ ] Query returns results for all sample papers
- [ ] LLM integration works (if API key configured)
- [ ] No linter errors: `ruff check scripts/`
- [ ] No type errors: `mypy scripts/ --ignore-missing-imports`
- [ ] Documentation is up to date

## Next Steps

After successful testing:

1. **Refactoring:** Use test suite to verify changes don't break functionality
2. **Extension:** Add new scripts and test incrementally
3. **Production:** Scale up to full dataset (147 papers)
4. **Monitoring:** Set up logging and error tracking

For AI-assisted refactoring with tools like Jules:
- Ensure all tests pass before starting
- Run tests after each refactoring iteration
- Use `--skip-llm` for faster iteration
- Keep sample papers as regression benchmarks

