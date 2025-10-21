# 3. Local LLM for Entity Extraction Implementation Plan

## Overview
Local LLM for Entity Extraction uses on-device models for targeted entity identification, improving correlations at low cost and enabling KG-like benefits without APIs. It enhances extraction accuracy by 10-15% in scientific contexts.

## Implementation Steps
- **Setup Local LLM**: Install Ollama (ARM64-native) and pull a small model like Mistral 7B for entity queries (e.g., "extract key entities from this section").
- **Extraction Integration**: Add to `preprocess_sections.py` or a new script to process chunks locally, storing entities in metadata.
- **Retrieval Boost**: Use extracted entities in `query_local_rag.py` to prioritize relevant chunks.

## Integration Points
- Modify existing scripts: `preprocess_sections.py` (for extraction) and `query_local_rag.py` (for boosting).
- No changes to embeddings or ingestion.

## Required Tools/Libraries
- Ollama (for local LLM, MPS-enabled for M3).
- Mistral 7B model (~5GB RAM usage).
- Memory: Process 1-2 docs at a time to fit 16GB.

## Potential Challenges and Testing
- Challenge: Model accuracy may need fine-tuning; use domain-specific prompts.
- Testing: Validate on 5-10 docs; measure entity extraction precision. Aim for 10%+ improvement in linked queries.

## Expected Benefits
- Cost-effective entity handling, integrating seamlessly for better factuality without re-embedding.
