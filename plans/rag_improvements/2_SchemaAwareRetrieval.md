# 2. Schema-Aware Retrieval for Scientific Documents Implementation Plan (v2)

## Overview
This plan details the implementation of Schema-Aware Retrieval to improve the RAG system's factuality and data extraction capabilities. It introduces Pydantic schemas to structure retrieved information, a new scoring boost (`schema_boost`), and content pruning for cleaner outputs. This approach enhances the existing workflow without requiring any re-embedding.

## 1. Revised Workflow & New Parameters
The retrieval pipeline will be updated with a more granular, multi-stage pruning process:
-   **`--initial-k` (default: 150)**: Fetches a broad pool of candidates via hybrid search.
-   **`--spectre-k` (default: 100)**: Reranks the initial pool with Specter2 and keeps the top 100 candidates.
-   **`--top-k` (default: 50)**: The final number of results to be presented after schema-based boosting and scoring.

## 2. Schema Definition
We will start by defining two Pydantic schemas to capture key scientific data points:
-   **`QuantitativeResult`**: For specific numerical data (e.g., elemental composition, yields).
-   **`ExperimentalCondition`**: For parameters of experimental methods (e.g., temperature, pressure).

```python
# Example Schemas
from pydantic import BaseModel, Field
from typing import Optional

class QuantitativeResult(BaseModel):
    measurement_type: str = Field(description="e.g., 'Elemental Analysis'")
    property_name: str = Field(description="e.g., 'Carbon', 'Nitrogen'")
    value: float
    unit: str = Field(description="e.g., 'wt%', 'MJ/kg'")
    source_citation: Optional[str] = Field(default=None, description="e.g., 'Table 1'")

class ExperimentalCondition(BaseModel):
    process_name: str = Field(description="e.g., 'Hydrothermal Liquefaction'")
    parameter: str = Field(description="e.g., 'Temperature', 'Pressure'")
    value: str = Field(description="The value and unit, e.g., '350 °C'")
```

## 3. Implementation Steps
1.  **Update `query_local_rag.py` Arguments**:
    -   Add the `--spectre-k` command-line argument.

2.  **Inject Schema Extraction Logic**:
    -   **Injection Point**: After Specter2 reranking on the top `--initial-k` chunks.
    -   **Action**: For the top `--spectre-k` reranked chunks, use a local LLM (e.g., Mistral 7B via Ollama) or advanced regex to extract data matching the Pydantic schemas.
    -   **Scoring**: A `schema_boost` (e.g., `+0.25`) will be added to a chunk's score if it yields valid structured data.

3.  **Final Score Calculation**:
    -   A new `final_score` will be computed by combining the rerank score, hybrid score, and `schema_boost`.
    -   The results will be re-sorted based on this `final_score` and pruned to `--top-k`.

4.  **Content Pruning for Table Logs**:
    -   **Action**: Modify the `write_markdown` function. When generating the `tables.md` log, check if a chunk has associated structured data.
    -   **New Output**: If data exists, the log will contain the formatted structured data (e.g., a mini-table) and a small contextual snippet of the original text, instead of the full raw chunk. This makes the table log a clean, data-rich report.

## 4. Integration Points
-   Primarily modifies `query_local_rag.py`.
-   No changes to ingestion, preprocessing, or embeddings are needed.

## 5. Required Tools
-   **Pydantic**: For schema definition.
-   **Ollama + Local LLM (e.g., Mistral 7B)**: For the schema extraction step. (ARM64 compatible, runs on M3).

## 6. Validation
-   Run a query before and after the changes, as outlined in `0_ReadMeFirst.md`.
-   Manually evaluate the `tables.md` log to confirm that the output is cleaner and more structured.
-   Verify that chunks containing verifiable data receive a `schema_boost` and rank higher.
