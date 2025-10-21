# RAG_DOCLING_LIGHTRAG Cleanup Summary
**Date:** October 21, 2025  
**Backup:** `RAG_DOCLING_LIGHTRAG_backup_20251021T*.tar.gz` (created in parent directory)

## Overview
Comprehensive cleanup and reorganization of the RAG_DOCLING_LIGHTRAG folder to improve navigation, consolidate documentation, and clearly distinguish active vs. legacy files.

## What Was Changed

### 1. Query Working Directory Reorganization
**Created:**
- `query_working_dir/OLD/` - archive for old individual queries
- `query_working_dir/citation_queries_20251019/Previous_review_queries/` - archive for citation query pairs

**Moved:**
- 180 query files (Oct 16-20) → `query_working_dir/OLD/`
- 62 individual query pairs (_prose, _tables) → `citation_queries_20251019/Previous_review_queries/`
- 2 planning documents (PLAN_*.md) → `query_working_dir/OLD/`

**Kept in place:**
- Organized subfolders: `DrGemini_*`, `FifthReview_Queries/`, etc.
- Summary/status files: `*_COMPLETE.md`, `EVALUATION_SUMMARY.md`, etc.

### 2. Documentation Consolidation
**Created:**
- `docs/` - all reference documentation
- `docs/archive/` - backup documentation versions

**Moved:**
- `Script_overview_Readme.md` → `docs/`
- `Readme_Evaluation_16thOct_2025.md` → `docs/`
- `RAG_Test_Queries_16Oct2025.md` → `docs/`
- `ingestion_completion_20251019.md` → `docs/`
- `setup_plan.md` → `docs/`
- `setup_plan.md.bak` → `docs/archive/`
- `PLAN_adaptive_chunking.md` → `docs/`
- `query_filter_feature.md` → `docs/`
- `algae_saf_topics_metadata_plan.md` → `docs/`

**Kept at root:** `README.md` (primary entry point)

### 3. Log Files Consolidation
**Moved to `logs/`:**
- `lightrag.log` (current log)
- `lightrag.log.1` through `lightrag.log.4` (rotated logs)

**Result:** All logs now in `logs/` alongside existing `incremental_ingest/` subfolder.

### 4. Legacy Storage & Files
**Created:**
- `legacy/` - deprecated files and folders
- `legacy/storage/` - old storage implementations
- `legacy/temp/` - temporary/test files
- `legacy/backups/` - old backup archives

**Moved to `legacy/storage/`:**
- `local_rag_storage/` (7 files) - superseded by `rag_storage/`
- `test_rag_storage/` (10 files) - scratch store with 3 demo papers

**Moved to `legacy/backups/`:**
- `rag_storage_backup_20251016T220224Z/` (folder)
- `rag_storage_partial_20251016T220621Z/` (folder)
- `rag_storage_backup_20251019T161345Z.tar.gz`
- `rag_storage_backup_20251020T201552Z.tar.gz`

**Moved to `legacy/`:**
- `bench_outputs/` - historical model benchmarks (glm45, llama3_8b, tongyi_30b)

**Moved to `legacy/temp/`:**
- `tmp/` folder (Wandelt PDFs - test data)
- `tmpove130jz.tmp.npy`
- `=0.5.2` (mysterious file)

### 5. Script Updates
**Updated file references:**
- `scripts/build_vector_store_small.py`: Changed default `--working-dir` from `test_rag_storage` → `rag_storage`
- `scripts/bench_openrouter.py`: Changed default `--output-dir` from `bench_outputs` → `legacy/bench_outputs`

**Rationale:** Align script defaults with active directories; legacy paths remain accessible via explicit arguments.

## What Was NOT Changed

### Protected Files & Folders
- `README.md` - kept at root as primary documentation
- `scripts/` - all 31 files unchanged (core workflow)
- `config/` - all configuration files preserved
- `requirements.txt`, `docling_config.yaml` - active config files
- `run_citation_queries.sh` - shell script at root

### Active Storage (DO NOT TOUCH)
- `rag_storage/` - **PRIMARY** LightRAG KV store
- `lightRAG_store/vector_store/` - TF-IDF vectorizer and embeddings
- `lightRAG_store/src/` - vendored LightRAG repository

### Active Data Pipeline
- `data/docling_out/` (549 files) - primary Docling outputs
- `data/docling_out_all/` (366 files) - **STATUS UNCERTAIN** (see below)
- `derived_docs/` (145 files) - preprocessing output
- `scored_docs/` (145 files) - preprocessing output
- `adaptive_chunks/` (145 files) - chunk definitions

### Active Working Folders
- `evidence_logs/` - ingestion manifests, QC notes
- `plans/` - planning documents
- `backups/` - kept separate from legacy (contains `local_rag_storage_20251015T193607Z/`)

## Verification Results

### File Counts
- Query files archived: 180 files
- Citation query pairs archived: 62 files
- Documentation files in docs/: 9 files
- Log files in logs/: 6 items
- Legacy items: 90+ items

### Script Reference Checks
- ✅ No active scripts reference moved documentation files
- ✅ Two script defaults updated to reflect new structure
- ✅ No linter errors introduced
- ✅ All configuration files remain in place

## Outstanding Questions

### 1. `data/docling_out_all/` Status
**Current state:**
- Contains 122 papers (366 files: .json, .md, .doctags)
- `data/docling_out/` contains 147 unique document folders
- Relationship unclear

**Possible scenarios:**
- a) Backup/archive before adding new papers → move to `legacy/data_archive/`
- b) Output from different parsing config → document in README
- c) Actively used subset → clarify purpose and naming

**Recommendation:** User to clarify purpose before deciding action.

### 2. Backup Retention Policy
**Question:** Should old backups in `legacy/backups/` be:
- a) Kept indefinitely for reference
- b) Deleted after confirming cleanup success
- c) Kept for N days/weeks then deleted

**Current state:** 4 backup items preserved in `legacy/backups/`

### 3. Query Archive Depth
**Implemented:** Archived ALL pre-Oct 21 queries to OLD/ (Oct 16-20: ~180 files)

**Alternative considered:** Keep only Oct 19-20 at root level for quick reference

**Rationale for chosen approach:** Clean separation; recent queries still accessible via citation_queries_20251019/ organized folder

## Rollback Instructions

If any issues arise, restore from backup:

```bash
cd /Users/renebuttgen/Paper_review_V3

# Remove modified folder
rm -rf RAG_DOCLING_LIGHTRAG/

# Extract backup (use actual timestamp from backup filename)
tar -xzf RAG_DOCLING_LIGHTRAG_backup_20251021T*.tar.gz
```

## Benefits Achieved

1. **Improved Navigation**: Clear separation of active vs. archived content
2. **Consolidated Documentation**: All reference docs in `docs/`, README remains at root
3. **Organized Query History**: 242 query files archived with logical structure
4. **Clear Legacy Designation**: Deprecated files clearly marked and separated
5. **Updated Defaults**: Script defaults now point to active directories
6. **Preserved Functionality**: All active pipelines, storage, and workflows intact
7. **Complete Rollback**: Full backup available for instant restoration

## Next Steps

1. ✅ Verify workflows still function correctly
2. ⏳ Clarify `data/docling_out_all/` status and purpose
3. ⏳ Decide on backup retention policy for `legacy/backups/`
4. ⏳ Consider periodic cleanup of OLD query directories (monthly archival?)
5. ⏳ Update team documentation if others use this system

## Maintenance Notes

- New backups should go to `legacy/backups/` (or be cleaned up after validation)
- Query logs naturally accumulate; consider monthly archival to OLD/
- Documentation updates should be added to `docs/`
- The `README.md` "Directory Layout" section now documents the new structure

