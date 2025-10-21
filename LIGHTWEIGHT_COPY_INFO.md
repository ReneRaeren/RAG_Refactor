# Lightweight GitHub Copy - Information

**Created:** October 21, 2025  
**Size:** 68 MB (vs. 12.7 GB original)  
**Reduction:** 99.5%

## What's Included

### ✅ Complete Codebase
- **31 Python scripts** in `scripts/` (all workflow automation)
- **Configuration files** (docling_config.yaml, requirements.txt, settings.yaml)
- **Shell scripts** (run_citation_queries.sh)

### ✅ Complete Documentation
- **README.md** - Main documentation with quick start
- **ARCHITECTURE.md** - System design and data flow
- **TESTING_GUIDE.md** - Comprehensive testing procedures
- **docs/** - All planning documents and historical notes
- **plans/** - System improvement plans

### ✅ Sample Data (3 Papers)
1. **Wandelt_2025** (196 KB)
   - Short paper for quick testing
   - Fast iteration cycles
   
2. **1-s2.0-S2213343717304542-main** (7.8 MB)
   - Medium-sized research paper
   - Typical use case
   
3. **Amhamed_2024_SAFE_Simulations** (43 MB)
   - Large paper with complex layout
   - Multiple tables for extraction testing

**Each paper includes:**
- Docling outputs (JSON, MD, doctags)
- Preprocessing outputs (derived_docs, scored_docs, adaptive_chunks)

### ✅ Minimal Vector Store
- **TF-IDF vectorizer** (tfidf_vectorizer.joblib)
- **Chunk metadata** (filtered for sample papers)
- Ready for immediate testing

### ✅ Configuration Templates
- **.env.example** - All environment variables documented
- **.gitignore** - Comprehensive ignore patterns
- **Query examples** - 2-3 sample queries for reference

## What's Excluded

### ❌ Large Data Files (12+ GB saved)
- 144/147 papers from `data/docling_out/`
- Bulk preprocessing outputs
- Historical query logs

### ❌ Vector Store Backups (4.3 GB saved)
- 7 partial vector store snapshots
- Historical embeddings
- TF-IDF matrices (regenerable)

### ❌ LightRAG Source Code (169 MB)
- Vendored LightRAG repository
- **Alternative:** Add as git submodule
  ```bash
  git submodule add https://github.com/HKUDS/LightRAG.git lightRAG_store/src/LightRAG_repo
  ```

### ❌ Storage Directories (1.6 GB saved)
- `rag_storage/` - regenerable from sample papers
- `legacy/` - deprecated files
- `backups/` - old backup archives

### ❌ Embeddings (5+ GB saved)
- `embeddings.npy` - regenerable
- `embedding_norms.npy` - regenerable
- Models download on first use (~500 MB)

## Intended Use Cases

### ✅ Perfect For:
1. **AI-assisted refactoring** (Jules, Cursor, etc.)
   - Small enough for fast context loading
   - Complete enough to understand architecture
   - Testable with sample data

2. **Development and debugging**
   - Fast iteration cycles
   - Test changes immediately
   - No need for full dataset

3. **Code review and analysis**
   - All scripts visible
   - Clear documentation
   - Working examples

4. **Learning the system**
   - Manageable size
   - Complete workflow examples
   - Step-by-step testing guide

### ❌ Not Suitable For:
1. **Production deployment** - Use full dataset
2. **Performance benchmarking** - Limited sample size
3. **Large-scale ingestion** - Only 3 sample papers
4. **Complete literature search** - 144 papers excluded

## Rebuilding Full Functionality

### Regenerate Vector Store with Embeddings
```bash
python scripts/build_vector_store_small.py \
    --working-dir demo_storage \
    --output-dir lightRAG_store/vector_store
```

### Ingest Sample Papers
```bash
python scripts/ingest_lightrag.py \
    --adaptive-dir adaptive_chunks \
    --doc-id Wandelt_2025 \
    --max-gleaning 0
```

### Add LightRAG Source (Git Submodule)
```bash
git submodule add https://github.com/HKUDS/LightRAG.git lightRAG_store/src/LightRAG_repo
git submodule update --init --recursive
```

## GitHub Repository Preparation

### Initialize Repository
```bash
cd RAG_DOCLING_LIGHTRAG_github
git init
git add .
git commit -m "Initial commit: Lightweight development copy"
```

### Add Remote and Push
```bash
git remote add origin https://github.com/yourusername/repo-name.git
git branch -M main
git push -u origin main
```

### Recommended Repository Settings
- **Visibility:** Private (contains research data) or Public (if cleared)
- **Topics:** `rag`, `retrieval`, `scientific-papers`, `nlp`, `lightrag`
- **License:** Add appropriate license for research code
- **Branch protection:** Protect `main` branch

## AI Assistant Instructions

### For Claude/GPT/Jules

When refactoring this codebase:

1. **Test frequently** - Use sample papers to verify changes
   ```bash
   python scripts/query_local_rag.py "test" --skip-llm --top-k 3
   ```

2. **Preserve provenance** - Always maintain page/coordinate tracking
   - Check: `grep -r "provenance" scripts/`

3. **Maintain modularity** - Scripts should remain standalone
   - Each script has clear input/output
   - See ARCHITECTURE.md for dependencies

4. **Follow conventions**
   - Type hints for new functions
   - Docstrings (Google style)
   - Black formatting
   - Ruff linting

5. **Regenerable artifacts**
   - Vector stores can be rebuilt
   - Preprocessing outputs are deterministic
   - Only raw PDFs + code are irreplaceable

### Key Files to Understand First
1. `scripts/query_local_rag.py` - Main query logic (~1300 lines)
2. `scripts/ingest_lightrag.py` - Ingestion pipeline (~600 lines)
3. `scripts/adaptive_chunker.py` - Chunking strategy (~400 lines)
4. `ARCHITECTURE.md` - System overview

### Testing After Changes
```bash
# Quick smoke test
python -c "from scripts.query_local_rag import load_chunks; print('✓ OK')"

# Integration test
python scripts/query_local_rag.py \
    "What are the main results?" \
    --skip-llm \
    --filter-doc-id Wandelt_2025 \
    --top-k 3
```

## Full Dataset Access

To work with the complete dataset (147 papers, 12.7 GB):

1. Contact repository maintainer
2. Download full backup tarball
3. Extract to working directory
4. Rebuild vector store:
   ```bash
   python scripts/build_vector_store_small.py \
       --working-dir rag_storage \
       --output-dir lightRAG_store/vector_store
   ```

## Maintenance

### Keep Lightweight
- Archive old query logs regularly
- Don't commit large binary files
- Use `.gitignore` patterns
- Regenerate vector stores as needed

### Sync with Full Version
- Pull script updates from main branch
- Keep documentation current
- Test changes with sample data
- Validate before merging to full

## Questions or Issues?

1. **Imports failing?** Check `requirements.txt` and Python version (3.10+)
2. **API errors?** Verify `.env` has `GOOGLE_API_KEY`
3. **Model download fails?** Check network and huggingface access
4. **Query returns nothing?** Rebuild vector store with samples

See **TESTING_GUIDE.md** for detailed troubleshooting.

## Version History

- **v1.0** (2025-10-21) - Initial lightweight copy
  - 3 sample papers
  - Complete codebase
  - Full documentation
  - 68 MB total size

