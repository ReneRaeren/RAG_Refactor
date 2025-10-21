# 4. Hybrid Semantic + Symbolic Systems Implementation Plan

## Overview
Hybrid Semantic + Symbolic Systems combine embeddings with rules (e.g., for equations/tables) to improve handling of structured scientific data, boosting factuality by 10-15%. It augments your hybrid retrieval without re-embedding.

## Implementation Steps
- **Add Symbolic Processing**: Integrate SymPy for parsing equations or tables in chunks.
- **Rule Integration**: Modify `query_local_rag.py` to apply symbolic filters (e.g., "must align with table data") before semantic reranking.
- **Hybrid Logic**: Blend symbolic checks with existing TF-IDF + embedding scores.

## Integration Points
- Modify existing scripts: `query_local_rag.py` for rule application; potentially `adaptive_chunker.py` for symbolic tagging.
- No embedding changes needed.

## Required Tools/Libraries
- SymPy (small, ~5MB, ARM64-compatible).
- Existing NumPy/Sklearn for blending.
- Memory: Low overhead; use CPU for rules.

## Potential Challenges and Testing
- Challenge: Balancing symbolic and semantic elements; tune weights.
- Testing: Test on 5-10 queries with tables; evaluate structured data accuracy. Target 10%+ improvement.

## Expected Benefits
- Enhances structured scientific retrieval, integrating easily for better correlations.
