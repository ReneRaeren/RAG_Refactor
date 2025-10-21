# RAG Improvement Plans: Overview and Scope

## Purpose of These Plans
These planning documents outline targeted enhancements to your existing RAG (Retrieval-Augmented Generation) system, which uses Docling for PDF parsing and LightRAG for hybrid vector-graph retrieval. The focus is on improving retrieval quality for scientific applications, emphasizing ground truth accuracy, citation factuality, and correlations (e.g., linking methods to results) over mere similarity. Each plan provides a concise, actionable outline for integration, prioritizing methods that do not require re-embedding your database to avoid the ~12-hour process.

## General Approach
- **Scope**: The plans cover five ranked topics (1-5) for incremental improvements, sorted by potential impact on factuality and efficiency. Implementations are designed for local execution on your MacBook Pro M3 (ARM64, 16GB RAM), using lightweight tools and existing embeddings.
- **Key Principles**:
  - **No Re-Embedding**: All plans leverage your current vector store without regeneration.
  - **Scientific Focus**: Enhancements target citation accuracy, entity linking, and structured data handling for research workflows.
  - **Hardware Constraints**: Plans use CPU/MPS-optimized libraries (e.g., SpaCy, Ollama) with batch processing to stay under RAM limits.
  - **Testing and Validation**: Each includes testing steps on subsets (5-10 documents) to measure gains (e.g., 10-20% improvement in precision) before full rollout.
- **Integration**: Plans modify existing scripts (e.g., `query_local_rag.py`, `preprocess_sections.py`) for seamless adoption.

## Scope of the Endeavor
This initiative aims to evolve your RAG system into a more accurate, correlation-driven tool for scientific literature review, reducing reliance on similarity-based retrieval while maintaining efficiency. By implementing these plans iteratively (starting with high-impact ones like Entity-Centric Retrieval), you can achieve better factuality without major overhauls, supporting your research on topics like SAF (Sustainable Aviation Fuel). The overall goal is to enhance query reliability for complex, evidence-based scientific queries, aligning with your requirements for neutral, logic-first analysis.

## Current RAG System State
- **Main README**: Located at `/RAG_DOCLING_LIGHTRAG/README.md` – This provides a comprehensive overview of the system's architecture, workflow, and usage instructions.
- **Script Overview**: Found in `/RAG_DOCLING_LIGHTRAG/Script_overview_Readme.md` – This file lists and briefly explains all Python scripts in the `/scripts/` directory, including their purposes and whether they are actively used or utility scripts.
- **Post-Project Updates**: After completing any improvement project (e.g., implementing a plan from 1-5), update the main README to reflect changes, ensuring documentation stays current for future reference and maintenance.

## Environment and Dependencies
All implementation work should be performed within the project's existing Python virtual environment to ensure consistency.

-   **Virtual Environment**: The project uses a virtual environment located at `RAG_DOCLING_LIGHTRAG/.venv`. Please ensure it is activated before running any scripts (e.g., `source RAG_DOCLING_LIGHTRAG/.venv/bin/activate`).
-   **New Dependencies**: Each implementation plan will specify any new Python packages required (e.g., `pydantic`, `ollama`). These should be installed into the activated virtual environment using `pip install`.
-   **Updating Requirements**: After successfully implementing a plan and installing new packages, it is good practice to update the project's dependency list by running `pip freeze > requirements.txt` from within the `RAG_DOCLING_LIGHTRAG` directory.

## How to Proceed
- **Before Starting**: Create a timestamped backup of your RAG system (e.g., copy the entire `/RAG_DOCLING_LIGHTRAG/` directory with a date stamp like `backup_20251018`) to ensure easy rollback if needed.
- **Improvement Criteria**: Any enhancement must improve quality (e.g., accuracy, factuality), reduce "noise" (e.g., irrelevant results), reduce token size for later LLM ingestion, or a combination—but **DO NOT LOSE QUALITY**. 

To validate: make a query to the system BEFORE you change anything and save the query and the results in the corresponding "X_PLAN.md" file (attach a chapter at the end). Then redo the same query AFTER all changes are applied. 
The evaluation will then be manually done by the user.
