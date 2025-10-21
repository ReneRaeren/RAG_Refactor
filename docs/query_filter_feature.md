# Query Filter Feature Added
**Date**: 2025-10-19  
**Feature**: `--filter-doc-id` parameter for document-specific queries

---

## What Was Added

Modified `scripts/query_local_rag.py` to support filtering query results to specific documents.

### Implementation Details

**Location**: Lines 1061-1066, 1110-1122  
**Behavior**: 
- Accepts multiple `--filter-doc-id` flags (repeatable)
- Filters chunks **after hybrid retrieval** but **before Specter2 reranking**
- Maintains all scoring/boosting logic (numeric, schema, table siblings)
- Shows warning if no results found for specified doc_id(s)

### Code Changes

1. **Argument Parser** (line 1061-1066):
```python
parser.add_argument(
    "--filter-doc-id",
    action="append",
    default=None,
    help="Filter results to only include chunks from specified document ID(s) (repeatable).",
)
```

2. **Filtering Logic** (lines 1110-1122):
```python
# Apply doc_id filtering if requested
if args.filter_doc_id:
    filter_doc_ids = set(args.filter_doc_id)
    filtered_pairs = [
        (hit, ctx) for hit, ctx in zip(top_hits, contexts)
        if ctx.get("doc_id") in filter_doc_ids
    ]
    if filtered_pairs:
        top_hits, contexts = zip(*filtered_pairs)
        top_hits, contexts = list(top_hits), list(contexts)
    else:
        print(f"WARNING: No results found for doc_id filter: {', '.join(filter_doc_ids)}")
        top_hits, contexts = [], []
```

---

## Usage Examples

### Query Single Paper
```bash
python scripts/query_local_rag.py \
  "What are the SAFE simulation results?" \
  --filter-doc-id Amhamed_2024_SAFE_Simulations \
  --initial-k 100 \
  --top-k 10 \
  --skip-llm
```

**Output**:
- Only chunks from `Amhamed_2024_SAFE_Simulations`
- Prose and table chunks separated
- Full scoring details (lexical, semantic, rerank, boosts)

### Query Multiple Papers
```bash
python scripts/query_local_rag.py \
  "Compare carbon and nitrogen content in biocrude" \
  --filter-doc-id Amhamed_2024_SAFE_Simulations \
  --filter-doc-id Webber_2024_Lignin_Deoxygenation \
  --filter-doc-id Song_2024_Emission_Properties \
  --initial-k 150 \
  --top-k 15 \
  --top-k-tables 10 \
  --skip-llm
```

**Output**:
- Results from all 3 specified papers only
- Table chunks with structured data extraction (C%, N%, O%, HHV)
- Comparative analysis across filtered papers

### With LLM Summarization
```bash
python scripts/query_local_rag.py \
  "What are the key findings on circular aviation economy?" \
  --filter-doc-id Khalifa_2024_Circular_Aviation \
  --initial-k 50 \
  --top-k 8 \
  --semantic-weight 0.6
```

**Output**:
- Chunks from Khalifa paper only
- Gemini-generated summary based on filtered chunks
- Markdown logs with full provenance

---

## Important Notes

### 1. Use `--initial-k` for Better Results
When filtering, **increase `--initial-k`** to ensure the filtered paper(s) appear in the initial hybrid retrieval pool:

```bash
# ❌ BAD: initial-k defaults to top-k (5), may miss filtered docs
python scripts/query_local_rag.py "query" --filter-doc-id Paper_A --top-k 5

# ✅ GOOD: initial-k=100 ensures broader initial pool before filtering
python scripts/query_local_rag.py "query" --filter-doc-id Paper_A --initial-k 100 --top-k 5
```

**Recommended initial-k values**:
- Single paper: `--initial-k 50-100`
- 2-3 papers: `--initial-k 100-150`
- 4+ papers: `--initial-k 150-200`

### 2. Available Document IDs

To find valid doc_ids for filtering, check the ingested papers:

```bash
python -c "
import json
with open('rag_storage/kv_store_doc_status.json') as f:
    status = json.load(f)
    print('Available doc_ids:')
    for doc_id in sorted(status.keys()):
        chunks = len(status[doc_id].get('chunks_list', []))
        print(f'  - {doc_id} ({chunks} chunks)')
"
```

### 3. Filtering Occurs Before Reranking

**Retrieval Pipeline with Filter**:
1. Hybrid TF-IDF + semantic retrieval (initial-k candidates)
2. Numeric boost applied
3. **← FILTER HERE** (doc_id filtering)
4. Specter2 reranking
5. Prune to spectre-k
6. Schema boost (regex extraction)
7. Table sibling expansion
8. Short chunk filtering
9. Final top-k (prose/tables separated)

This ensures filtered results still benefit from all advanced features (reranking, schema extraction, table expansion).

---

## Test Results

**Query**: "sustainable aviation fuel"  
**Filter**: `--filter-doc-id Amhamed_2024_SAFE_Simulations --filter-doc-id Khalifa_2024_Circular_Aviation`  
**Initial-k**: 100  
**Top-k**: 5

**Results**:
- ✓ Only chunks from specified 2 papers
- ✓ Prose chunks: 2 results (scores: 0.7927, 0.7187)
- ✓ Table chunks: 3 results (scores: 1.7327, 1.3777, 1.1657)
- ✓ Numeric boosts applied (0.22, 0.20, 0.28, 0.30)
- ✓ Table features detected (table-head, table-keywords, table-sibling)
- ✓ Logs written to `query_working_dir/`

---

## README Updated

Added documentation in **README.md** (lines 87-89):
```markdown
- **Filter by document**: Use `--filter-doc-id <doc_id>` (repeatable) to limit results to specific papers:  
  `python scripts/query_local_rag.py "What are the SAFE simulation results?" --filter-doc-id Amhamed_2024_SAFE_Simulations --top-k 10`  
  Filtering occurs after hybrid retrieval but before reranking, ensuring you only see chunks from the specified document(s).
```

---

## Summary

✅ Feature implemented and tested  
✅ README updated with usage examples  
✅ Works with single or multiple doc_ids  
✅ Maintains all advanced retrieval features  
✅ Clear warning when no results found  

**Ready to use immediately!**

