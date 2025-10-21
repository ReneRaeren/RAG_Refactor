# Plan: Structured Table Extraction for Enhanced RAG

**Version:** 1.0
**Date:** 2025-10-17

## 1. Executive Summary

The goal of this initiative is to improve the performance, efficiency, and accuracy of the existing RAG system by treating tables as structured data entities rather than as simple text within larger chunks.

This will be achieved through a two-phase approach:
1.  **Offline Processing:** A Python script will parse both the structured `DoclingDocument` JSON files and corresponding markdown files to extract tables and their relevant context into new, structured JSON files. Manual review and approval required before proceeding.
2.  **RAG Integration:** A new, table-specific vector index will be created. The RAG pipeline will be updated to query both the existing text chunk index and the new table index, providing the final synthesis LLM with a richer, more precise, and token-efficient context.

This approach moves the system from a simple "retrieve-then-read" model to a more advanced "Small-to-Big" architecture, where small, semantic pointers to data are retrieved first, and the larger content is fetched on demand.

## 2. Phase 1: Offline Table Extraction and Structuring

This phase focuses on creating a reliable, offline data pipeline to process the source documents.

### Script: `extract_tables.py`

-   **Goal:** To parse all `DoclingDocument` JSON files and extract structured information about every table.
-   **Dependencies:** Leverages existing project dependencies (`docling`, `pandas`) with standard Python libraries (json, os, re). No additional packages required.
-   **Virtual Environment:** Must be run within `/Users/renebuttgen/Paper_review_V3/RAG_DOCLING_LIGHTRAG/.venv` to ensure compatibility.
-   **Input Directory:** The script will recursively scan `/Users/renebuttgen/Paper_review_V3/RAG_DOCLING_LIGHTRAG/data/docling_out/`.
-   **Source Files:** The script will read both `*main.json` files (structured output from Docling) and corresponding `*.md` files for cross-validation. The JSON provides the primary structured data source, while markdown files offer supplementary validation to ensure accuracy and avoid mislabeling of table content.

### Core Logic

For each `*main.json` file processed:
1.  **Load Data:** The script will load both the JSON document and corresponding markdown file into memory for cross-validation.
2.  **Find Tables:** It will navigate the `DoclingDocument` schema to identify all objects labeled as `"table"`.
3.  **Cross-validate with Markdown:** Table locations and content will be validated against the markdown file to ensure accuracy and prevent mislabeling.
4.  **Extract Context:** For each table found, the script will extract the following information:
    *   **`table_id`**: A unique identifier for the table within the document (e.g., "Table 1", "Table 2").
    *   **`paper_id`**: The name of the source document (e.g., `1-s2.0-S0016236122033129-main`).
    *   **`source_path`**: The file path to the original `*main.json` file, serving as a direct pointer.
    *   **`caption`**: The table's caption text, identified from adjacent text elements in the JSON schema.
    *   **`content_markdown`**: The full table content, converted into clean markdown format from the structured row/cell data in the JSON.
    *   **`references_in_text`**: A list of all sentences from the document's text blocks that explicitly refer to this table (e.g., "As shown in Table 1...").
    *   **`surrounding_context`**: The full text of the paragraphs immediately preceding and following the table to provide essential context for interpretation.

### Output

-   For each `paper_name.json` input file, the script will generate a `paper_name_tables.json` file in the same directory.
-   This output file will contain a list of structured JSON objects, one for each table, as defined above.
-   **Manual Review Step:** Generated table files will be saved for manual inspection and validation before proceeding to Phase 2.

## 2.5. Manual Review and Validation (Gate for Phase 2)

Before proceeding to Phase 2, all generated `*_tables.json` files will undergo manual review:

1. **Validation Checklist:**
   - Verify table content accuracy against original source documents
   - Check caption extraction and context relevance
   - Confirm text references to tables are correctly identified
   - Validate surrounding context appropriateness
   - Ensure no data loss or mislabeling occurred during extraction

2. **Review Process:**
   - Table files will be generated and saved to the `data/docling_out/` directory
   - Manual inspection period for quality assessment
   - User approval required before Phase 2 implementation begins

3. **Rollback Option:** If issues are found during review, the extraction script can be refined and re-run before proceeding.

## 3. Phase 2: RAG Pipeline Integration

This phase details how the structured table data will be incorporated into the live RAG system.

### 3.1. Indexing Strategy

1.  **Create New Vector Index:** A new, separate vector search index (e.g., in ChromaDB, FAISS, etc.) will be created, named `tables_index`. This will exist alongside the current `text_chunks_index`.
2.  **Generate Embeddings:**
    *   The indexing pipeline will process all `*_tables.json` files.
    *   For each table object, a single text document will be created for embedding. This document will be a concatenation of the most semantically rich, human-language fields: **`caption` + `references_in_text` + `surrounding_context`**.
    *   **Crucially, the raw `content_markdown` of the table itself will not be part of the embedded text.** The goal is to embed the *meaning and context* of the table, not the raw data.
3.  **Store Metadata:**
    *   The generated embedding will be stored in the `tables_index`.
    *   The **entire JSON object** for the table (including `table_id`, `paper_id`, `source_path`, and the `content_markdown`) will be stored as the metadata associated with the vector.

### 3.2. Query-Time Retrieval & Synthesis Strategy

1.  **Dual Querying:** When a user submits a query, the system will execute the query against **both** the `text_chunks_index` and the `tables_index` in parallel.
2.  **Aggregate Results:** The application will retrieve the top-k results from both searches. The results will be a heterogeneous list containing:
    *   Standard text chunks from the original index.
    *   Structured table objects (the full metadata, retrieved from the `tables_index`).
3.  **Final Synthesis Prompt:** The final prompt sent to the synthesis LLM will be intelligently structured to handle this mixed-media context. This gives the LLM precise, well-organized information.

    **Example Prompt Structure:**

    ```
    You are a research assistant. Please provide a comprehensive answer to the user's question based on the following context. The context includes standard text passages and structured data tables.

    User Question:
    {{user_query}}

    --- CONTEXT ---

    [Retrieved Text Passages]
    Chunk 1 (Source: {{paper_id_1}}): {{text_content_1}}
    Chunk 2 (Source: {{paper_id_2}}): {{text_content_2}}
    ...

    [Retrieved Tables]
    Table from {{table_1.paper_id}} (ID: {{table_1.table_id}})
    Caption: {{table_1.caption}}
    Context: {{table_1.surrounding_context}}
    Content:
    {{table_1.content_markdown}}

    Table from {{table_2.paper_id}} (ID: {{table_2.table_id}})
    ...

    --- END OF CONTEXT ---

    Please synthesize your answer below, citing the sources as needed.
    ```
