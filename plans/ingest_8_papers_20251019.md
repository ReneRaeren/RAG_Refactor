# Ingestion Plan: 8 New Papers to RAG Storage
**Date**: 2025-10-19  
**Target**: Append 8 new Docling-converted papers to existing RAG database  
**Backup**: `rag_storage_backup_20251019T161345Z.tar.gz` (85MB)

---

## ✅ Query Features Confirmed

You were correct about the query phase! The `query_local_rag.py` script (1272 lines) includes:

1. **Multi-stage K parameters**: ✓
   - `--initial-k` (initial candidate pool)
   - `--spectre-k` (after Specter2 reranking, default: 100)
   - `--top-k` (final results)
   - `--top-k-prose` / `--top-k-tables` (separate limits per category)

2. **Regex-based KG generation**: ✓
   - **32 regex patterns** across 5 properties (Carbon, Nitrogen, Oxygen, Sulfur, HHV)
   - Extracts structured data from **both tables AND prose**
   - Validates ranges, deduplicates, outputs `QuantitativeResult` objects
   - Applies **+0.25 schema boost** to chunks with valid data
   - See lines 271-443 in `query_local_rag.py`

**Full query review added below** in "Query Script Review" section (lines 330-422).

---

## Papers to Ingest

From `/Users/renebuttgen/Paper_review_V3/RAG_DOCLING_LIGHTRAG/data/docling_out/`:

1. **Amhamed_2024_SAFE_Simulations** (1089 lines, 40MB JSON, 2.7MB MD)
2. **Braun_2024_Net_Zero** (432 lines, 15MB JSON, 641KB MD)
3. **Detsios_2023_Alternative_Fuels** (628 lines, 25MB JSON, 1.0MB MD)
4. **Khalifa_2024_Circular_Aviation** (580 lines, 30MB JSON, 2.2MB MD)
5. **Kurzawska_2024_Alternative_Fuels** (563 lines, 21MB JSON, 729KB MD)
6. **Song_2024_Emission_Properties** (543 lines, 29MB JSON, 1.0MB MD)
7. **Webber_2024_Lignin_Deoxygenation** (487 lines, 23MB JSON, 2.0MB MD)
8. **Xu_2024_Economic_Management** (597 lines, 23MB JSON, 1.6MB MD)

**Total**: ~4,919 lines, ~206MB JSON, ~11.8MB markdown

---

## Critical Findings from Script Review

### ✓ Safe to Proceed
1. **Backup created**: `rag_storage_backup_20251019T161345Z.tar.gz` (85MB)
2. **TF-IDF vectorizer exists**: 2.3MB, trained on 122 papers, ready for scoring
3. **Environment configured**: `.env` has GOOGLE_API_KEY, WORKING_DIR=rag_storage
4. **KG extraction disabled**: ENABLE_KG not set → no Gemma API calls during ingestion
5. **Local embeddings**: Uses BAAI/bge-base-en-v1.5 (768-dim) to avoid API quota
6. **All 8 papers verified NEW**: None have derived_docs/scored_docs/adaptive_chunks outputs yet

### ⚠️ Important Adjustments to Original Plan
1. **Preprocessing scripts (1-3) lack --doc-id filtering**: They process all files in input directories
   - **Impact**: Will scan 130 papers but only CREATE outputs for 8 new ones (safe, no overwrites)
   - Original plan incorrectly assumed --doc-id support for these scripts
2. **Step 2 (score_sections.py) uses existing TF-IDF model**: No retraining, just applies to new papers
3. **Large papers may need timeout extension**: Amhamed (40MB JSON) could trigger embedding timeouts
   - **Mitigation**: Use `EMBEDDING_TIMEOUT=240` env var
4. **References sections are single-chunked**: No splitting for bibliography sections (by design)

### ✓ Script Validation Summary
- **preprocess_sections.py**: Robust heading detection, proper cleaning, safe file creation
- **score_sections.py**: Uses existing vectorizer, safe fallback logic (≥1 paragraph always kept)
- **adaptive_chunker.py**: Validates section count match, proper token accounting
- **ingest_lightrag.py**: Supports --doc-id, adaptive chunking, local embeddings, proper error handling
- **update_vector_store_incremental.py**: Incremental updates, backup support, comprehensive validation

---

## Current RAG System State

**Working Directory**: `/Users/renebuttgen/Paper_review_V3/RAG_DOCLING_LIGHTRAG/rag_storage/`

**Current Storage Contents**:
- `kv_store_doc_status.json` – tracks processed documents
- `kv_store_text_chunks.json` – text chunks from processed papers
- `kv_store_full_docs.json` – complete document metadata
- `kv_store_full_entities.json` – extracted entities (if KG enabled)
- `kv_store_full_relations.json` – entity relationships
- `vdb_chunks.json` – vector embeddings for chunks
- `vdb_entities.json` – entity embeddings
- `vdb_relationships.json` – relationship embeddings
- `graph_chunk_entity_relation.graphml` – knowledge graph structure

**Vector Store**: `/Users/renebuttgen/Paper_review_V3/RAG_DOCLING_LIGHTRAG/lightRAG_store/vector_store/`
- Contains TF-IDF vectorizer and local BGE embeddings
- Used by preprocessing pipeline for paragraph scoring

---

## Ingestion Strategy

Following the **incremental ingestion workflow** documented in README (lines 39-99), which consists of:

### Phase 1: Adaptive Preprocessing Stack
Each paper must go through TF-IDF-driven preprocessing before LightRAG ingestion:

1. **Section Detection & Tagging** (`preprocess_sections.py`)
   - Detects headings (markdown, all caps, dotted leaders)
   - Tags sections as `detail`, `big_chunk`, or skip (references/appendices)
   - Drops boilerplate (captions, footers)
   - **Output**: `derived_docs/<doc_id>.json`

2. **Paragraph Scoring** (`score_sections.py`)
   - Uses TF-IDF vectorizer from `lightRAG_store/vector_store/tfidf_vectorizer.joblib`
   - Marks strongest paragraphs per section
   - Balances recall vs. API cost
   - **Output**: `scored_docs/<doc_id>.json`

3. **Chunk Synthesis** (`adaptive_chunker.py`)
   - Applies scored paragraph selections
   - Creates chunks with appropriate sizes (1600 tokens for detail, 3000 for big chunks)
   - Keeps references as single-pass chunks
   - **Output**: `adaptive_chunks/<doc_id>.json`

### Phase 2: LightRAG Ingestion

4. **Ingest into LightRAG** (`ingest_lightrag.py`)
   - Uses local embeddings via `BAAI/bge-base-en-v1.5`
   - Processes adaptive chunks (not default tokenizer-based chunking)
   - KG extraction disabled by default (`ENABLE_KG=false`)
   - **Updates**: All `rag_storage/*.json` files + embeddings

### Phase 3: Vector Store Update

5. **Incremental Vector Store Update** (`update_vector_store_incremental.py`)
   - Appends chunk metadata
   - Updates TF-IDF rows (incremental fit)
   - Generates/appends retrieval embeddings
   - **Maintains**: `lightRAG_store/vector_store/` artefacts

---

## Script Review Findings

### Script 1: `preprocess_sections.py` (199 lines)
**Purpose**: Parse markdown into structured sections with tags (detail/big_chunk/skip)  
**Key Logic**:
- Detects headings via markdown (#), ALL CAPS, dotted leaders, or capitalized text ending with ":"
- Tags sections: "skip" (references/appendix/acknowledgements), "big_chunk" (introduction), "detail" (methods/results/discussion)
- Cleans boilerplate: figure/table captions, page numbers/footers
- Outputs JSON: `{doc_id, source_path, sections: [{heading, tag, text}]}`

**Findings**:
- ✓ Robust heading detection with multiple patterns
- ✓ Properly filters skip sections before output
- ⚠️ NO --doc-id filter support; processes all markdown files in --doc-root
- ✓ Safe: Creates new files in output-dir without touching originals
- **Impact**: Will process all 130+ papers in data/docling_out, but only new ones lacking derived_docs/*.json output

### Script 2: `score_sections.py` (184 lines)
**Purpose**: Apply TF-IDF scoring to paragraphs, mark which to keep  
**Key Logic**:
- Loads pre-trained vectorizer from `lightRAG_store/vector_store/tfidf_vectorizer.joblib` (2.3MB, exists ✓)
- Splits section text into paragraphs (double-newline separated)
- Scores each paragraph using TF-IDF L2 norm
- Keeps: top-k paragraphs (default k=2) + any above percentile threshold (default 40th)
- Always keeps ≥1 paragraph per section

**Findings**:
- ✓ Uses existing TF-IDF model (no retraining during this step)
- ✓ Safe fallback: ensures at least one paragraph survives per section
- ⚠️ NO --doc-id filter support; processes all JSON in --derived-dir
- ✓ Stats tracking: records paragraphs_total, paragraphs_kept, median per section
- **Impact**: Will process all derived_docs/*.json files (122 existing + 8 new = 130)

### Script 3: `adaptive_chunker.py` (279 lines)
**Purpose**: Generate final chunk definitions from scored sections  
**Key Logic**:
- Merges derived_docs (full text) + scored_docs (keep flags)
- Creates chunks using tiktoken (gpt-4o-mini encoder)
- Chunk sizes: 1600 tokens (detail), 3000 tokens (big_chunk/references)
- Overlap: 20 tokens for detail sections, 0 for big_chunk
- Jaccard similarity prevents redundant overlaps
- Each chunk gets: chunk_id (MD5-based), content, section_heading, section_tag, token_count, order

**Findings**:
- ✓ Requires BOTH derived_docs/*.json AND scored_docs/*.json to exist
- ✓ Validates section count match between derived and scored
- ⚠️ NO --doc-id filter support; processes matching pairs in --derived-dir
- ✓ Stats: tokens_before, tokens_after, chunks_estimated_before, chunks_after
- ⚠️ References sections are treated as single chunks (no splitting)
- **Impact**: Will only process papers with both derived + scored outputs (8 new papers)

### Script 4: `ingest_lightrag.py` (588 lines)
**Purpose**: Ingest documents into LightRAG with adaptive chunking  
**Key Logic**:
- Uses local embeddings: `BAAI/bge-base-en-v1.5` (768-dim) via `encode_retrieval()`
- KG extraction controlled by `ENABLE_KG` env var (defaults to false → noop_complete)
- Custom chunking: reads `adaptive_chunks/{doc_id}.json` if available, else falls back to token-based
- Context variables track current doc_id for adaptive chunking
- Skips documents already marked "processed" in kv_store_doc_status.json (unless --no-skip-existing)
- Backfills doc_id fields in chunks after ingestion
- Updates: kv_store_text_chunks.json, kv_store_full_docs.json, vdb_chunks.json

**Findings**:
- ✓ Supports --doc-id filter (repeatable flag)
- ✓ ENABLE_KG not set in .env → defaults to false (no Gemma API calls)
- ✓ Local embeddings avoid API quota issues
- ✓ Adaptive chunks override default chunking (via adaptive_chunking_func)
- ⚠️ async/threading for embeddings - may need EMBEDDING_TIMEOUT env var for large papers
- ✓ Proper error handling: falls back to default chunking if adaptive_chunks/*.json missing
- **Impact**: Processes only specified --doc-id entries; uses adaptive_chunks/*.json outputs

### Script 5: `update_vector_store_incremental.py` (155 lines)
**Purpose**: Orchestrate incremental updates to TF-IDF + embeddings + metadata  
**Key Logic**:
- Delegates to 3 sub-scripts:
  - `update_chunk_metadata.py`: appends to chunk_metadata.jsonl
  - `update_tfidf_incremental.py`: appends rows to tfidf_matrix.joblib
  - `update_embeddings_incremental.py`: appends to embeddings.npy + embedding_norms.npy
- Uses `collect_new_chunk_records()` to gather chunks for specified doc_ids from kv_store_text_chunks.json
- Validates: checks missing doc_ids, missing chunks, skips already-present chunks
- Creates optional manifest JSON for traceability

**Findings**:
- ✓ Supports --doc-id filter (required, repeatable)
- ✓ Skip flags: --skip-metadata, --skip-tfidf, --skip-embeddings (for partial updates)
- ✓ Backup option: creates chunk_metadata.jsonl.bak before appending (unless --no-backup)
- ✓ Error handling: returns exit code 2 if doc_id missing, 3 if chunks missing
- ⚠️ Requires documents to already be ingested via ingest_lightrag.py
- ⚠️ TF-IDF append doesn't refit vectorizer, just expands matrix (incremental)
- **Impact**: Updates vector store artefacts for retrieval; safe incremental approach

**Helper Scripts Deep Dive** (689 additional lines reviewed):

#### `vector_store_incremental_utils.py` (198 lines)
**Purpose**: Shared data structures and collection logic for all incremental updates

**Key Features**:
- `ChunkRecord` dataclass: Normalized representation (chunk_id, doc_id, text, metadata, provenance)
- `CollectionResult` dataclass: Tracks records, counts, skipped, missing items
- `collect_new_chunk_records()`: Main collection function (lines 83-197)
  - Loads from `kv_store_doc_status.json` and `kv_store_text_chunks.json`
  - Reads existing chunk IDs from `chunk_metadata.jsonl` to avoid duplicates
  - Loads bibliographic metadata from `doc_bibliography_metadata.json` if available
  - Enriches chunks with folder paths, titles, authors, journal, year, DOI
  - Validates: missing doc_ids, missing chunks, duplicate prevention
  - Returns structured `CollectionResult` with comprehensive diagnostics

**Metadata Enrichment Logic** (lines 149-168):
- Tries multiple ID candidates: chunk_doc_id, doc_id, file stem, parent folder
- Merges bibliographic metadata when available
- Falls back gracefully if metadata missing

**Findings**:
- ✓ Robust error handling with detailed diagnostics
- ✓ Automatic deduplication via existing_ids set
- ✓ Metadata cascade: tries multiple sources for enrichment
- ✓ Thread-safe: immutable dataclasses

#### `update_chunk_metadata.py` (177 lines)
**Purpose**: Append new chunks to `chunk_metadata.jsonl`

**Key Features**:
- Atomic append: ensures trailing newline before appending
- Backup creation: copies to `.bak` before modifications (unless --no-backup)
- Manifest generation: writes JSON log of appended chunk IDs (optional)
- JSONL format: one chunk per line for streaming reads

**Safety Mechanisms**:
- `_ensure_trailing_newline()`: Prevents malformed JSONL
- Backup created before any writes
- Manifest tracks exactly what was appended

**Findings**:
- ✓ Safe append-only operations
- ✓ Preserves existing data integrity
- ✓ Traceability via manifest logs
- ✓ Can run standalone with --doc-id

#### `update_tfidf_incremental.py` (146 lines)
**Purpose**: Append TF-IDF rows for new chunks

**Key Features**:
- Loads existing vectorizer (no retraining, uses existing vocabulary)
- Transforms new chunk texts using `.transform()` (not `.fit_transform()`)
- Sparse matrix operations: `scipy.sparse.vstack()` for memory efficiency
- Atomic writes: temp file + atomic rename via `_write_atomic_joblib()`
- Row count validation: ensures no data loss during concatenation

**TF-IDF Logic** (lines 38-68):
- Preserves existing matrix shape and sparsity
- Appends new rows without modifying existing rows
- Uses CSR format for efficient row operations
- Validates: vectorizer exists, matrix exists, row counts match

**Findings**:
- ✓ Truly incremental: no retraining, just transforms new data
- ⚠️ Vocabulary frozen: new terms not in existing vectorizer are ignored
- ✓ Memory efficient: sparse matrices only
- ✓ Atomic writes prevent corruption if interrupted
- **Impact**: New papers scored against existing vocabulary (reasonable for domain-specific corpus)

#### `update_embeddings_incremental.py` (168 lines)
**Purpose**: Append BGE embeddings for new chunks

**Key Features**:
- Uses `encode_retrieval()` from `local_models.py` (BAAI/bge-base-en-v1.5)
- Loads existing embeddings and norms from `.npy` files
- Computes L2 norms for new embeddings
- Atomic writes: temp file + atomic rename via `_write_atomic_npy()`
- Validation: shape checks, row count alignment

**Embedding Logic** (lines 49-84):
- Concatenates existing + new embeddings (numpy arrays)
- Computes norms for similarity search optimization
- Ensures embeddings and norms stay synchronized
- Float32 precision for memory efficiency

**Findings**:
- ✓ Uses same local model as ingestion (consistent embeddings)
- ✓ Batch processing support via --batch-size
- ✓ No API calls (local BGE encoding)
- ✓ Atomic writes prevent corruption
- ✓ Norms precomputed for faster cosine similarity
- **Impact**: New papers immediately searchable via semantic retrieval

---

## Detailed Execution Plan

### Step 0: Verify Prerequisites
```bash
cd /Users/renebuttgen/Paper_review_V3/RAG_DOCLING_LIGHTRAG
source .venv/bin/activate  # or activate appropriate venv
```

**Check**:
- [ ] `.env` file exists with `GOOGLE_API_KEY` and `WORKING_DIR=rag_storage`
- [ ] TF-IDF vectorizer exists: `lightRAG_store/vector_store/tfidf_vectorizer.joblib`
- [ ] All 8 papers have complete Docling output (`.json`, `.md`, `.doctags`)

### Step 1: Preprocess Sections (All Papers)
```bash
python scripts/preprocess_sections.py \
  --doc-root data/docling_out \
  --output-dir derived_docs
```

**⚠️ IMPORTANT**: This script iterates ALL markdown files in data/docling_out (~130 papers) and OVERWRITES output files in derived_docs/. It will reprocess the 122 existing papers + 8 new ones. This is SAFE (outputs are deterministic) but slower than targeted processing. Script does not support --doc-id filtering.

**Performance Note**: Reprocessing 130 papers takes ~2-3 minutes. For faster execution, could manually isolate 8 new papers, but not necessary.

**Expected Output**: 8 NEW files + 122 REFRESHED files in `derived_docs/` (total 130):
- `Amhamed_2024_SAFE_Simulations.json`
- `Braun_2024_Net_Zero.json`
- `Detsios_2023_Alternative_Fuels.json`
- `Khalifa_2024_Circular_Aviation.json`
- `Kurzawska_2024_Alternative_Fuels.json`
- `Song_2024_Emission_Properties.json`
- `Webber_2024_Lignin_Deoxygenation.json`
- `Xu_2024_Economic_Management.json`

### Step 2: Score Paragraphs (TF-IDF Filtering)
```bash
python scripts/score_sections.py \
  --derived-dir derived_docs \
  --output-dir scored_docs \
  --top-k 2 \
  --percentile 40
```

**⚠️ IMPORTANT**: Script iterates ALL JSON files in derived_docs/ (~130) and OVERWRITES output files. Will reprocess 122 existing + 8 new papers. Uses existing `tfidf_vectorizer.joblib` (2.3MB, no retraining). SAFE but slower than targeted processing. Takes ~3-5 minutes for 130 papers.

**Expected Output**: 8 NEW files + 122 REFRESHED files in `scored_docs/` (total 130) with paragraph importance scores

### Step 3: Generate Adaptive Chunks
```bash
python scripts/adaptive_chunker.py \
  --derived-dir derived_docs \
  --scored-dir scored_docs \
  --output-dir adaptive_chunks \
  --detail-chunk-size 1600 \
  --detail-overlap 20 \
  --big-chunk-size 3000
```

**⚠️ IMPORTANT**: Script processes ALL papers with matching derived_docs/*.json AND scored_docs/*.json pairs (~130). OVERWRITES output files. Will reprocess 122 existing + 8 new papers. Takes ~1-2 minutes for 130 papers. SAFE (uses tiktoken deterministically).

**Expected Output**: 8 NEW files + 122 REFRESHED files in `adaptive_chunks/` (total 130) with final chunk definitions

### Step 4: Ingest into LightRAG
```bash
# Set environment variables for large paper handling
export EMBEDDING_TIMEOUT=240
export EMBEDDING_FUNC_MAX_ASYNC=2
export LOCAL_EMBED_BATCH_SIZE=4

# Run ingestion with --doc-id filters
python scripts/ingest_lightrag.py \
  --adaptive-dir adaptive_chunks \
  --max-gleaning 0 \
  --doc-id Amhamed_2024_SAFE_Simulations \
  --doc-id Braun_2024_Net_Zero \
  --doc-id Detsios_2023_Alternative_Fuels \
  --doc-id Khalifa_2024_Circular_Aviation \
  --doc-id Kurzawska_2024_Alternative_Fuels \
  --doc-id Song_2024_Emission_Properties \
  --doc-id Webber_2024_Lignin_Deoxygenation \
  --doc-id Xu_2024_Economic_Management
```

**Notes**:
- Removed `--no-skip-existing` flag to respect existing processed documents
- `ENABLE_KG` not set in .env → defaults to false (no entity extraction, no Gemma API calls)
- `EMBEDDING_TIMEOUT=240` handles large papers like Amhamed (40MB JSON)
- `EMBEDDING_FUNC_MAX_ASYNC=2` prevents overload with concurrent async embedding tasks
- `LOCAL_EMBED_BATCH_SIZE=4` balances throughput vs. memory usage

**Expected Updates**:
- `rag_storage/kv_store_doc_status.json` – marks 8 papers as "processed"
- `rag_storage/kv_store_text_chunks.json` – appends chunks
- `rag_storage/kv_store_full_docs.json` – appends document metadata
- `rag_storage/vdb_chunks.json` – appends chunk embeddings

### Step 5: Update Vector Store (Incremental)
```bash
python scripts/update_vector_store_incremental.py \
  --doc-id Amhamed_2024_SAFE_Simulations \
  --doc-id Braun_2024_Net_Zero \
  --doc-id Detsios_2023_Alternative_Fuels \
  --doc-id Khalifa_2024_Circular_Aviation \
  --doc-id Kurzawska_2024_Alternative_Fuels \
  --doc-id Song_2024_Emission_Properties \
  --doc-id Webber_2024_Lignin_Deoxygenation \
  --doc-id Xu_2024_Economic_Management \
  --manifest logs/incremental_ingest/ingest_8_papers_20251019.json
```

**Expected Updates**:
- Appends chunk metadata to `lightRAG_store/vector_store/chunk_metadata.jsonl`
- Incremental TF-IDF update (appends rows without full refit)
- Appends embeddings to `lightRAG_store/vector_store/chunk_embeddings.npy`
- Creates manifest log for traceability

---

---

## Query Script Review (query_local_rag.py)

### Advanced Retrieval Features Confirmed ✓

**Script**: `query_local_rag.py` (1272 lines) + `local_models.py` (138 lines)

#### 1. Multi-Stage K Parameters (Lines 996-1114)
- **`--initial-k`**: Initial candidate pool size (defaults to `--top-k` if not set)
- **`--spectre-k`**: Candidates retained after Specter2 reranking (default: 100)
- **`--top-k`**: Final number of results after filtering (default: 5)
- **`--top-k-prose`**: Final prose (non-table) results (defaults to `--top-k`)
- **`--top-k-tables`**: Final table results (defaults to `--top-k`)

**Flow**: initial_k → hybrid TF-IDF+semantic → numeric boost → Specter2 rerank → prune to spectre_k → schema boost → table expansion → filter short chunks → final top_k (prose/tables separated)

#### 2. Regex-Based Structured Data Extraction (Lines 271-443)
✓ **Comprehensive multi-pattern regex extraction** implemented in `extract_structured_data_regex()`:

**Extracted Properties**:
- **Carbon**: 7 patterns (table cells, prose, C%, carbon content, dry basis)
- **Nitrogen**: 7 patterns (N%, nitrogen content, with units)
- **Oxygen**: 7 patterns (O%, oxygen content, dry basis)
- **Sulfur**: 7 patterns (S%, sulphur variants, ppm conversion)
- **HHV**: 4 patterns (MJ/kg, heating value, energy density)

**Validation**:
- Range checks: C/N/O/S (0-100 wt%), HHV (10-50 MJ/kg)
- Duplicate detection (same property, similar value)
- Outputs structured `QuantitativeResult` objects with measurement_type, property_name, value, unit

**Schema Boost**: Chunks containing valid structured data receive +0.25 score boost (line 433)

**This IS the "KG generation" feature**: Extracts structured knowledge from unstructured text using domain-specific regex patterns.

#### 3. Additional Advanced Features

**Table Detection & Expansion** (lines 511-678):
- `expand_with_table_siblings()`: Finds related table chunks via proximity and references
- `find_nearby_table_chunk()`: Searches within ±6 chunk offset
- `find_table_chunk_by_label()`: Matches "Table 1", "Table-2", etc.
- `is_table_like()`: Detects tables via pipe symbols, units, numeric density
- Max 8 table siblings added per query

**Numeric Signal Boosting** (lines 198-268):
- `numeric_signal_score()`: Heuristic scoring for elemental analysis tables
- Boosts based on: table phrases, unit terms (wt%, %), element names, digit count, pipe symbols
- `TABLE_HEAD_BOOST`: +0.25 for table headers
- `TABLE_KEYWORD_UNIT_BOOST`: +0.1 per matching column (max +0.3)

**Keyword Targeting** (lines 126-136):
- `resolve_table_keyword_targets()`: Maps query to table columns
- Predefined mappings: oxygen→o%, nitrogen→n%, sulfur→s%, hhv→heating value
- Ensures relevant table columns are prioritized

**Specter2 Scientific Reranking** (lines 726-763):
- Uses `allenai/specter2` (scientific paper embeddings)
- Blends hybrid scores (70%) + rerank scores (30%)
- Preserves numeric boosts during reranking
- Can be disabled with `--no-rerank`

**Short Chunk Filtering** (lines 766-791):
- `--min-words` (default: 35) filters boilerplate
- Exception: Short chunks with numeric_boost > 0 are retained
- Marked with `retained_short` flag in logs

**Separate Prose/Table Logging** (lines 1146-1267):
- Splits results into prose chunks vs. table chunks
- Separate markdown logs for each category
- Independent top-k limits per category

**Clean Chunk Processing** (lines 88-123):
- Strips base64 image blobs from markdown
- Removes inline data URIs
- Reduces token counts for embedding/LLM

#### 4. Local Model Configuration (local_models.py)

**Retrieval Embeddings**:
- Model: `BAAI/bge-base-en-v1.5` (768-dim)
- Device: Auto-detect (MPS > CUDA > CPU)
- Env vars: `LOCAL_RETRIEVAL_MODEL`, `LOCAL_EMBED_DEVICE`, `LOCAL_RETRIEVAL_MAX_LENGTH`

**Reranking Embeddings**:
- Model: `allenai/specter2` (scientific domain)
- Custom adapter loading for Specter2
- Env vars: `LOCAL_RERANK_MODEL`, `LOCAL_RERANK_MAX_LENGTH`

**Batch Processing**:
- Default batch size: 8 (configurable via `LOCAL_EMBED_BATCH_SIZE`)
- Thread-safe singleton pattern
- Lazy loading (models loaded on first use)

---

## Verification Steps

After ingestion, run the following checks:

### 1. Check Document Status
```bash
python -c "
import json
with open('rag_storage/kv_store_doc_status.json') as f:
    status = json.load(f)
    for doc_id in ['Amhamed_2024_SAFE_Simulations', 'Braun_2024_Net_Zero', 
                   'Detsios_2023_Alternative_Fuels', 'Khalifa_2024_Circular_Aviation',
                   'Kurzawska_2024_Alternative_Fuels', 'Song_2024_Emission_Properties',
                   'Webber_2024_Lignin_Deoxygenation', 'Xu_2024_Economic_Management']:
        print(f'{doc_id}: {status.get(doc_id, \"NOT FOUND\")}')"
```
**Expected**: All 8 papers should show `"processed"` status.

### 2. Count Total Chunks
```bash
python -c "
import json
with open('rag_storage/kv_store_text_chunks.json') as f:
    chunks = json.load(f)
    print(f'Total chunks in storage: {len(chunks)}')"
```

### 3. Verify Vector Store Consistency
```bash
python -c "
import json
import numpy as np
# Check chunk count matches embedding count
with open('rag_storage/kv_store_text_chunks.json') as f:
    chunks = json.load(f)
with open('rag_storage/vdb_chunks.json') as f:
    embeddings = json.load(f)
print(f'Chunks: {len(chunks)}, Embeddings: {len(embeddings)}')"
```
**Expected**: Chunk count should match embedding count.

### 4. Test Query Retrieval with Advanced Features
```bash
# Basic query with multi-stage k parameters
python scripts/query_local_rag.py \
  "What is the carbon and nitrogen content in hydrothermal liquefaction biocrude?" \
  --initial-k 50 \
  --spectre-k 100 \
  --top-k 10 \
  --top-k-tables 8 \
  --top-k-prose 5 \
  --semantic-weight 0.4 \
  --min-words 35 \
  --skip-llm

# Expected outputs:
# - Initial pool: 50 candidates from hybrid TF-IDF+semantic retrieval
# - After Specter2 rerank: pruned to 100 (spectre-k)
# - After schema boost & table expansion: structured data detected, table siblings added
# - Final: 8 table chunks + 5 prose chunks logged separately
# - Quantitative results extracted via regex (C%, N%, O%, S%, HHV values)
# - Two log files: query_<timestamp>_prose.md and query_<timestamp>_tables.md
```

**Expected Results**:
- Retrieval from newly ingested papers (8 new + 122 existing)
- Structured data extraction showing Carbon/Nitrogen values with units
- Table chunks with `table_head_boost`, `table_keyword_boost`, `schema_boost` scores
- Separate prose/table logs with provenance (doc_id, page, coordinates)
- Quantitative results logged in markdown (measurement_type, property_name, value, unit)

### 5. Spot-Check Provenance
```bash
python scripts/extract_quote.py Amhamed_2024_SAFE_Simulations "sustainable aviation fuel"
```
**Expected**: Should return matching snippets from the source markdown.

---

## Rollback Procedure (If Needed)

If ingestion corrupts the storage or introduces errors:

```bash
cd /Users/renebuttgen/Paper_review_V3/RAG_DOCLING_LIGHTRAG

# Remove corrupted storage
rm -rf rag_storage/

# Restore from backup
tar -xzf rag_storage_backup_20251019T161345Z.tar.gz

# Verify restoration
ls -lh rag_storage/
```

---

## Risk Assessment

**Low Risk**:
- Adaptive preprocessing (Steps 1-3) is read-only; no impact on existing storage
- Backup created before any modifications
- Incremental updates append data; existing chunks remain unchanged

**Medium Risk**:
- TF-IDF incremental update (Step 5) modifies the vectorizer
  - **Mitigation**: The script should preserve existing vectors; if issues arise, can rebuild from scratch using `build_vector_store_small.py`

**Failure Modes**:
1. **Embedding timeout**: Large papers (Amhamed: 40MB JSON) may exceed default timeout
   - **Fix**: Use `EMBEDDING_TIMEOUT=240` environment variable
2. **Memory issues**: Processing 8 papers simultaneously may strain RAM
   - **Fix**: Process in 2-3 batches if needed
3. **API quota**: If `ENABLE_KG=true`, Gemma calls could hit quota
   - **Fix**: Keep `ENABLE_KG=false` (default)

---

## Estimated Resource Usage

**Disk Space**:
- Preprocessing outputs: ~25MB (derived_docs + scored_docs + adaptive_chunks)
- LightRAG storage growth: ~50-100MB (chunks + embeddings)
- **Total**: ~75-125MB additional space

**Time Estimates** (M2 MacBook, local embeddings):
- Step 1 (Preprocessing): ~2-3 minutes (processes all 130 papers due to lack of --doc-id filtering)
- Step 2 (Scoring): ~3-5 minutes (TF-IDF scoring for 130 papers)
- Step 3 (Chunking): ~1-2 minutes (tiktoken chunking for 130 papers)
- Step 4 (Ingestion): ~10-15 minutes (local BGE encoding, ONLY 8 new papers via --doc-id)
- Step 5 (Vector Update): ~5-8 minutes (incremental updates for 8 papers)
- **Total**: ~20-35 minutes (preprocessing overhead unavoidable without script modifications)

**API Calls**:
- With `ENABLE_KG=false`: Minimal (no Gemma calls during ingestion)
- With `ENABLE_KG=true`: ~500-1000 Gemma calls (not recommended)

---

## Post-Ingestion Tasks

After successful ingestion:

1. **Update Documentation**:
   - Log ingestion details in `evidence_logs/`
   - Update any research notes referencing these papers

2. **Quality Checks**:
   - Run test queries to verify retrieval quality
   - Check chunk count distribution across papers
   - Verify provenance traces for spot-check quotes

3. **Cleanup** (optional):
   - Remove intermediate preprocessing files if disk space is constrained:
     ```bash
     rm -rf derived_docs/*.json scored_docs/*.json
     # Keep adaptive_chunks/*.json for traceability
     ```

4. **Backup New State**:
   - Create a new backup after successful ingestion:
     ```bash
     tar -czf "rag_storage_backup_post_8papers_$(date +%Y%m%dT%H%M%S)Z.tar.gz" rag_storage/
     ```

---

## Executive Summary

### Script Review Completed ✓
All **11 scripts** reviewed line-by-line (total: **3,283 lines of code**):

**Main Scripts** (2,594 lines):
- **preprocess_sections.py** (199 lines): Section detection & tagging
- **score_sections.py** (184 lines): TF-IDF paragraph scoring
- **adaptive_chunker.py** (279 lines): Chunk synthesis with token accounting
- **ingest_lightrag.py** (588 lines): LightRAG ingestion with adaptive chunks
- **update_vector_store_incremental.py** (155 lines): Vector store orchestration
- **query_local_rag.py** (1272 lines): Hybrid retrieval with regex-based structured extraction
- **local_models.py** (138 lines): Local BGE & Specter2 model management

**Helper Scripts** (689 lines):
- **vector_store_incremental_utils.py** (198 lines): Shared collection logic & dataclasses
- **update_chunk_metadata.py** (177 lines): JSONL metadata appender
- **update_tfidf_incremental.py** (146 lines): Sparse matrix TF-IDF appender
- **update_embeddings_incremental.py** (168 lines): BGE embedding appender

### Key Discoveries

**Ingestion Scripts**:
1. **Preprocessing scripts lack --doc-id filtering**: Will reprocess all 130 papers (safe, deterministic)
2. **Ingestion uses local embeddings**: No API quota concerns (BAAI/bge-base-en-v1.5)
3. **KG extraction disabled by default**: No Gemma API calls during ingestion
4. **Backup created successfully**: 85MB compressed, ready for rollback if needed
5. **All prerequisites verified**: TF-IDF vectorizer exists, .env configured, 8 papers are NEW

**Query Features** (User Confirmation):
6. **Multi-stage k parameters confirmed**: `--initial-k`, `--spectre-k`, `--top-k`, `--top-k-prose`, `--top-k-tables`
7. **Regex-based structured extraction confirmed**: Extracts C/N/O/S/HHV from tables & prose with 32 patterns
8. **Schema boost applied**: +0.25 score for chunks with valid quantitative data
9. **Table sibling expansion**: Finds related tables via proximity & references (±6 chunk offset)
10. **Specter2 scientific reranking**: allenai/specter2 with 70/30 hybrid blend

**Helper Scripts** (Deep Dive):
11. **Incremental updates are truly atomic**: Temp files + rename prevents corruption if interrupted
12. **TF-IDF vocabulary frozen**: New papers scored against existing 122-paper vocabulary (appropriate for domain corpus)
13. **Metadata enrichment cascade**: Tries multiple ID sources (chunk_doc_id, doc_id, file paths) to merge bibliographic data
14. **Automatic deduplication**: Reads existing chunk_metadata.jsonl to skip already-processed chunks
15. **Comprehensive validation**: Missing doc_ids → exit code 2, missing chunks → exit code 3, with detailed diagnostics

### Plan Adjustments Made
- Removed --doc-id flags from preprocessing steps (not supported)
- Added environment variables for large paper handling (EMBEDDING_TIMEOUT=240)
- Clarified that steps 1-3 will reprocess all 130 papers (adds ~6-10 minutes overhead)
- Updated time estimates to reflect full preprocessing (20-35 minutes total)
- Emphasized that step 4 (ingestion) only processes 8 new papers via --doc-id filtering

### Risk Assessment: LOW
- ✓ Backup created before any modifications
- ✓ Preprocessing is deterministic (safe to reprocess existing papers)
- ✓ Ingestion uses skip-existing logic (won't reprocess already-ingested papers)
- ✓ Vector store updates are incremental (append-only)
- ✓ Local embeddings avoid API quota issues
- ✓ Comprehensive validation and rollback procedures documented

### Ready to Proceed
This plan follows the established incremental ingestion workflow:
1. Adaptive preprocessing to reduce token/API load (reprocesses 130 papers safely)
2. Local embedding generation (no quota impact, only 8 new papers)
3. Incremental vector store updates (preserves existing data)
4. Comprehensive verification and rollback capability

**Awaiting approval to execute Steps 0-5.**

