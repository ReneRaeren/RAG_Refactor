# 5. Rule-Based or Heuristic KG Construction Implementation Plan

## Overview
Rule-Based or Heuristic KG Construction builds lightweight graphs using rules and patterns, improving context and correlations by 10% without heavy LLMs. It creates overlay graphs for your existing data.

## Implementation Steps
- **Graph Building**: Use NetworkX to construct graphs from Docling JSON (e.g., link sections by co-occurrences).
- **Heuristic Rules**: Define rules for entity relations (e.g., "methods connect to results").
- **Query Integration**: Add graph traversal in `query_local_rag.py` for enhanced retrieval.

## Integration Points
- Modify existing scripts: `ingest_lightrag.py` for graph addition; `query_local_rag.py` for traversal.
- No embedding alterations.

## Required Tools/Libraries
- NetworkX (lightweight, ~20MB, ARM64-compatible).
- Existing JSON data for inputs.
- Memory: Limit graphs to 100 nodes per doc to fit 16GB.

## Potential Challenges and Testing
- Challenge: Graph complexity may slow queries; optimize heuristics.
- Testing: Validate on 5-10 docs; measure context improvements. Aim for 10%+ correlation gains.

## Expected Benefits
- Provides KG-like benefits for better scientific context without re-embedding overhead.
