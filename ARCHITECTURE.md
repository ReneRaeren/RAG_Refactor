# System Architecture

## Overview

RAG_DOCLING_LIGHTRAG is a modular pipeline for ingesting research papers into a RAG (Retrieval-Augmented Generation) system optimized for scientific literature. The system uses adaptive chunking and TF-IDF-based paragraph filtering to minimize token costs while preserving document quality.

## Architecture Diagram

```
┌─────────────────┐
│   PDF Input     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Docling Parser │ ◄── docling_config.yaml
│  (+ MinerU)     │
└────────┬────────┘
         │
         ▼
┌─────────────────────────────────────┐
│  Docling Outputs                    │
│  ├── .json (structured document)    │
│  ├── .md (markdown)                 │
│  └── .doctags (page/coord metadata) │
└────────┬────────────────────────────┘
         │
         ▼
┌─────────────────────┐
│ Preprocessing Stack │
└─────────┬───────────┘
          │
          ├─► preprocess_sections.py ──► derived_docs/
          │   (section tagging)
          │
          ├─► score_sections.py ──────► scored_docs/
          │   (TF-IDF filtering)          (uses tfidf_vectorizer.joblib)
          │
          └─► adaptive_chunker.py ────► adaptive_chunks/
              (chunk synthesis)
                     │
                     ▼
┌─────────────────────────────────────┐
│         LightRAG Ingestion          │
│  ├── Local embeddings (BGE-base)    │
│  ├── Optional KG extraction (Gemini)│
│  └── Document status tracking       │
└────────┬────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────┐
│      LightRAG Storage               │
│  ├── rag_storage/ (KV store)        │
│  │   ├── kv_store_text_chunks.json │
│  │   ├── kv_store_doc_status.json  │
│  │   └── vdb_*.json                 │
│  └── lightRAG_store/vector_store/   │
│      ├── tfidf_vectorizer.joblib    │
│      ├── chunk_metadata.jsonl       │
│      └── embeddings.npy (optional)  │
└────────┬────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────┐
│      Query & Retrieval              │
│  ├── Hybrid search (TF-IDF + BGE)   │
│  ├── Specter2 reranking             │
│  ├── Table detection & boosting     │
│  └── Gemini summarization           │
└────────┬────────────────────────────┘
         │
         ▼
┌─────────────────────┐
│  Query Results      │
│  └── query_working_dir/
└─────────────────────┘
```

## Core Components

### 1. Document Parsing (`scripts/parse_pdf.py`)

**Purpose:** Convert PDFs to structured markdown with provenance tracking

**Key features:**
- Primary parser: Docling (IBM Research)
- Fallback parser: MinerU (for difficult PDFs)
- Output formats: JSON, Markdown, Doctags
- Preserves page numbers and bounding box coordinates

**Dependencies:**
- `docling` library
- `docling_config.yaml` (parsing configuration)

### 2. Preprocessing Stack

#### 2a. Section Tagging (`scripts/preprocess_sections.py`)

**Purpose:** Split documents into logical sections with metadata

**Process:**
1. Detect headings (markdown, all-caps, dotted leaders)
2. Tag sections: `detail`, `big_chunk`, `skip`
3. Filter boilerplate (captions, footers, acknowledgments)

**Output:** `derived_docs/<doc_id>.json`

```json
{
  "doc_id": "...",
  "sections": [
    {
      "tag": "detail",
      "heading": "Introduction",
      "paragraphs": ["..."]
    }
  ]
}
```

#### 2b. Paragraph Scoring (`scripts/score_sections.py`)

**Purpose:** Use TF-IDF to identify most informative paragraphs

**Process:**
1. Load pre-trained TF-IDF vectorizer
2. Score each paragraph vs document collection
3. Keep top-k paragraphs per section (configurable)

**Output:** `scored_docs/<doc_id>.json`

**Key parameters:**
- `--top-k`: Number of top-scoring paragraphs to retain
- `--percentile`: Alternative threshold (percentile-based)

#### 2c. Adaptive Chunking (`scripts/adaptive_chunker.py`)

**Purpose:** Synthesize chunks from scored paragraphs with dynamic token limits

**Process:**
1. Apply section-specific chunk sizes (intro=3000, detail=1600, refs=4000)
2. Preserve references as complete chunks
3. Add overlap between chunks (configurable)
4. Track token reduction stats

**Output:** `adaptive_chunks/<doc_id>.json`

```json
{
  "doc_id": "...",
  "chunks": [
    {
      "content": "...",
      "token_count": 1500,
      "chunk_order_index": 0
    }
  ],
  "stats": {...}
}
```

### 3. Vector Store Management

#### 3a. TF-IDF Store (`scripts/build_vector_store_small.py`)

**Purpose:** Build lexical search index from LightRAG chunks

**Artifacts:**
- `tfidf_vectorizer.joblib` - sklearn TfidfVectorizer
- `tfidf_matrix.joblib` - sparse term-document matrix
- `chunk_metadata.jsonl` - chunk text + metadata

**Incremental updates:** `scripts/update_tfidf_incremental.py`

#### 3b. Embedding Store (`scripts/local_models.py`)

**Purpose:** Manage local embedding models for semantic search

**Models:**
- Retrieval: `BAAI/bge-base-en-v1.5` (768-dim)
- Reranking: `allenai/specter2` (scientific papers)

**Artifacts:**
- `embeddings.npy` - dense embeddings matrix
- `embedding_norms.npy` - precomputed L2 norms

### 4. LightRAG Ingestion (`scripts/ingest_lightrag.py`)

**Purpose:** Ingest documents into LightRAG with optional KG extraction

**Process:**
1. Load adaptive chunks for document
2. Generate local embeddings (BGE-base)
3. Optional: Extract entities/relations (Gemini - requires ENABLE_KG=true)
4. Store in KV store with provenance

**Key features:**
- Context-aware chunking via `adaptive_chunking_func`
- Skips existing documents (unless `--no-skip-existing`)
- Stamps doc_id on all chunks for traceability

**Environment variables:**
- `WORKING_DIR` - storage location (default: `rag_storage`)
- `ENABLE_KG` - enable knowledge graph extraction
- `CHUNK_SIZE`, `CHUNK_OVERLAP_SIZE` - fallback chunking params

### 5. Hybrid Query System (`scripts/query_local_rag.py`)

**Purpose:** Retrieve and summarize relevant document chunks

**Query pipeline:**

```
User Query
    │
    ▼
┌─────────────────┐
│ Hybrid Retrieval│
│ ├─ TF-IDF       │
│ └─ BGE Semantic │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Heuristic Boosts│
│ ├─ Table detect │
│ ├─ Numeric data │
│ └─ Schema match │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Specter2 Rerank │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Table Sibling   │
│ Expansion       │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Filter Short    │
│ Chunks          │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Gemini Summary  │
└────────┬────────┘
         │
         ▼
    Results + Log
```

**Key parameters:**
- `--top-k`: Final number of chunks to return
- `--semantic-weight`: Balance TF-IDF vs embeddings (0-1)
- `--no-rerank`: Disable Specter2 reranking
- `--skip-llm`: Skip Gemini summarization
- `--filter-doc-id`: Limit results to specific documents

**Special features:**
- **Table detection:** Identifies chunks with tables via markdown pipes, numeric units
- **Schema extraction:** Regex-based extraction of elemental analysis, HHV, experimental conditions
- **Provenance tracking:** Every chunk includes page numbers and bounding boxes

## Data Flow

### Ingestion Flow

```
PDF → Docling → Preprocess → Score → Chunk → Ingest → Store
                   ↓           ↓       ↓
              derived_docs  scored  adaptive
                                    chunks
```

### Query Flow

```
Query → Hybrid Search → Rerank → Filter → Summarize → Log
           ↓
    TF-IDF + Embeddings
```

### Incremental Update Flow

```
New Paper → Docling → Preprocess Stack → Ingest
                                            ↓
                                    Update Vector Store
                                    ├─ TF-IDF matrix
                                    ├─ Embeddings
                                    └─ Metadata
```

## Storage Layout

### Active Storage
- `rag_storage/` - LightRAG KV store (PRIMARY)
  - JSON files for chunks, entities, relationships, doc status
- `lightRAG_store/vector_store/` - TF-IDF + embeddings
  - Used by both `score_sections.py` and `query_local_rag.py`

### Preprocessing Pipeline
- `data/docling_out/` - Docling outputs (per-document folders)
- `derived_docs/` - Tagged sections (one JSON per document)
- `scored_docs/` - TF-IDF scored paragraphs
- `adaptive_chunks/` - Final chunk definitions

## Configuration

### Environment Variables (`.env`)

| Variable | Purpose | Default |
|----------|---------|---------|
| `GOOGLE_API_KEY` | Gemini API access | Required for LLM |
| `WORKING_DIR` | LightRAG storage path | `rag_storage` |
| `LOCAL_RETRIEVAL_MODEL` | Embedding model | `BAAI/bge-base-en-v1.5` |
| `LOCAL_RERANK_MODEL` | Reranking model | `allenai/specter2` |
| `ENABLE_KG` | Knowledge graph extraction | `false` |
| `CHUNK_SIZE` | Default chunk size (tokens) | `1200` |
| `CHUNK_OVERLAP_SIZE` | Token overlap | `100` |

### Configuration Files

- `docling_config.yaml` - Docling parser settings
- `config/settings.yaml` - LightRAG configuration
- `requirements.txt` - Python dependencies

## Dependencies

### Core Libraries
- `docling` - PDF parsing
- `lightrag` - RAG framework
- `sentence-transformers` - local embeddings
- `scikit-learn` - TF-IDF vectorization
- `google-generativeai` - Gemini API
- `spacy` - NLP utilities

### Optional
- `mineru` - fallback PDF parser
- `httpx` - async HTTP for OpenRouter

## Extension Points

### Adding New Parsers
Implement in `scripts/parser_utils.py`:
```python
def parse_with_custom(pdf_path: Path, output_dir: Path) -> bool:
    # Parse PDF
    # Generate .json, .md, .doctags
    return success
```

### Adding New Filters
Extend `scripts/score_sections.py`:
```python
def custom_scoring_func(paragraph: str) -> float:
    # Return relevance score
    return score
```

### Adding New Embeddings
Update `scripts/local_models.py`:
```python
def encode_with_custom(texts: List[str]) -> np.ndarray:
    # Return embeddings
    return embeddings
```

## Performance Characteristics

### Ingestion
- Small paper (10 pages): ~30 seconds
- Medium paper (30 pages): ~2 minutes
- Large paper (50+ pages): ~5 minutes

### Query
- Hybrid search: <1 second (500 chunks)
- Specter2 rerank: ~2 seconds (100 candidates)
- Gemini summarization: ~3-5 seconds

### Storage
- Per paper: ~1-2 MB (chunks + metadata)
- TF-IDF vectorizer: ~2 MB (147 papers)
- Embeddings: ~5 MB per 1000 chunks

## Security Considerations

1. **API Keys:** Store in `.env`, never commit
2. **Sandboxed execution:** Scripts run in restricted environment by default
3. **Input validation:** PDF paths validated before parsing
4. **Output sanitization:** Base64 images stripped from chunks

## Maintenance

### Regular Tasks
1. **Rebuild TF-IDF** after ingesting 10+ papers
2. **Clean query logs** monthly (`query_working_dir/OLD/`)
3. **Update embeddings** if model changes
4. **Backup rag_storage** before major changes

### Monitoring
- Check `logs/lightrag.log` for errors
- Monitor `evidence_logs/ingest_batches.csv` for ingestion status
- Verify provenance with `scripts/traceability_check.py`

## Troubleshooting

### Docling Fails
- Try MinerU fallback: `python scripts/parse_pdf.py file.pdf --parser mineru`
- Check log: `logs/lightrag.log`

### Ingestion Slow
- Disable KG extraction: `ENABLE_KG=false`
- Reduce chunk size: `CHUNK_SIZE=800`

### Query Returns Nothing
- Rebuild vector store: `python scripts/build_vector_store_small.py`
- Check doc_id filter: `--filter-doc-id <doc_id>`

### High Token Costs
- Increase TF-IDF filtering: `--percentile 30` (stricter)
- Reduce chunk size: `--detail-chunk-size 1200`

## Future Enhancements

1. **Incremental TF-IDF:** Real-time updates without full rebuild
2. **Multi-modal:** Extract and index figures/charts
3. **Cross-document linking:** Citation network analysis
4. **Streaming ingestion:** Process papers as they arrive
5. **Distributed storage:** PostgreSQL/Neo4j backends

