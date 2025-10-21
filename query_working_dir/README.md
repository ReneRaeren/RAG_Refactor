# Query Working Directory

## Purpose

This directory stores query logs and results from `query_local_rag.py`. Each query generates detailed markdown logs showing retrieved chunks, scores, provenance, and LLM summaries.

## Log Files

Query logs are automatically generated with timestamps:
- `query_YYYYMMDDTHHMMSSz_prose.md` - Prose (non-table) chunks
- `query_YYYYMMDDTHHMMSSz_tables.md` - Table chunks

## Example Queries

This lightweight copy includes 2-3 example queries for reference.

## Log Structure

Each log file contains:

1. **Question** - The user query
2. **Retrieved Chunks** - Top-ranked chunks with:
   - Combined score (hybrid TF-IDF + semantic)
   - Lexical and semantic scores (normalized)
   - Optional rerank scores (Specter2)
   - Boost scores (numeric, table, schema)
   - Document metadata (title, authors, journal, DOI)
   - Provenance (page, coordinates, character span)
   - Full chunk text
3. **Gemini Prompt** - System and user prompts (if LLM used)
4. **Gemini Answer** - Generated summary (if LLM used)

## Query Types

### Basic Query
```bash
python scripts/query_local_rag.py "What are the main findings?"
```

### Query Without LLM
```bash
python scripts/query_local_rag.py "question" --skip-llm
```

### Filtered Query (Specific Document)
```bash
python scripts/query_local_rag.py "question" --filter-doc-id Wandelt_2025
```

### Table-Focused Query
```bash
python scripts/query_local_rag.py \
    "What is the elemental composition?" \
    --top-k 15 \
    --top-k-tables 10
```

## Archiving

Old queries are automatically moved to `OLD/` during cleanup to keep the directory manageable.

## Analysis

Logs can be analyzed for:
- Retrieval quality (score distributions)
- Provenance accuracy (page/coordinate validation)
- Table detection effectiveness
- LLM summarization quality

Example analysis:
```bash
# Count queries by date
ls query_*.md | cut -d'_' -f2 | cut -c1-8 | sort | uniq -c

# Find queries with high table boosts
grep -l "table_head_boost" query_*_tables.md

# Extract provenance information
grep -A3 "provenance:" query_*_prose.md | head -20
```

