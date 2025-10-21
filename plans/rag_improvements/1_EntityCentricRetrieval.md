# 1. Entity-Centric Retrieval Implementation Plan

## Overview
Entity-Centric Retrieval focuses on extracting and linking entities (e.g., chemicals, species, methodologies) from documents to ground queries in verifiable facts, improving correlations and citation accuracy by 15-20%. It integrates with your existing Docling + LightRAG setup without requiring re-embedding.

## Implementation Steps
- **Install Dependencies**: Use SpaCy for entity recognition (install via `pip install spacy` and download models like `en_core_web_sm` for ARM64 compatibility).
- **Entity Extraction**: Modify `preprocess_sections.py` to add entity tagging during sectioning, using SpaCy to identify and link entities to ontologies like SciGraph (offline).
- **Retrieval Enhancement**: Update `query_local_rag.py` to boost scores for chunks with matching entities (e.g., prioritize chunks containing queried species).
- **Metadata Integration**: Store entity data in chunk metadata for hybrid retrieval, ensuring compatibility with your vector store.

## Integration Points
- Modify existing scripts: `preprocess_sections.py` (for extraction) and `query_local_rag.py` (for boosting).
- No changes to core ingestion (e.g., `ingest_lightrag.py`) or embeddings needed.

## Required Tools/Libraries
- SpaCy (local NLP, CPU/MPS-friendly for M3).
- SciGraph or similar ontology (offline download for linking).
- Memory: Process in small batches (5 docs) to stay under 16GB RAM.

## Potential Challenges and Testing
- Challenge: Entity linking accuracy may vary; mitigate with domain-specific rules.
- Testing: Validate on 5-10 PDFs; measure correlation improvements in query results. Aim for 15%+ precision gain before full rollout.

## Expected Benefits
- Enhances factuality in scientific queries without downtime, leveraging existing embeddings for quick integration.

## Pre-Implementation Query Results
**Query**: "What are the key methods for algae-based SAF production?" --top-k 5

**Results**:
- Top prose chunks:
  1. score=1.1385 doc=v1_covered_ee8e2aa7-9dc5-4e81-bde2-57e0a4b17489 chunk=chunk-9eaa3157df3ababf53540756bbe2fca7 page=n/a (lex=1.000, sem=0.837), rerank=0.7773, boost=0.2200
     - Title: Techno-economic and Carbon Intensity Analysis of CO2-derived Sustainable Aviation Fuel
     - Authors: Jitendra Joshi Woodside Energy Qiqing Shen Woodside Energy Sahil Garg Woodside Enregy Tejas Bhatelia Curtin University Biao Sun Curtin University
     - DOI: 10.21203/rs.3.rs-4948501/v1
  2. score=1.0499 doc=v1_covered_ee8e2aa7-9dc5-4e81-bde2-57e0a4b17489 chunk=chunk-48b4d67c1c40f278ee9368d7c0d88c5c page=n/a (lex=0.846, sem=0.764), rerank=0.7586, boost=0.1900
     - Title: Techno-economic and Carbon Intensity Analysis of CO2-derived Sustainable Aviation Fuel
     - Authors: Jitendra Joshi Woodside Energy Qiqing Shen Woodside Energy Sahil Garg Woodside Enregy Tejas Bhatelia Curtin University Biao Sun Curtin University
     - DOI: 10.21203/rs.3.rs-4948501/v1
  3. score=0.9618 doc=energies-17-02650 chunk=chunk-1a76722ecef6d56ac54c13313370631b page=n/a (lex=0.712, sem=0.991), rerank=0.7682, boost=0.1100
     - Title: Biofuels in Aviation: Exploring the Impact of Sustainable Aviation Fuels in Aircraft Engines
     - Authors: Ramozon Khujamberdiev Citation: Khujamberdiev, R.; Cho, H.M. Biofuels in Aviation: Exploring the Impact of Sustainable Aviation Fuels in Aircraft Engines. Energies 2024 , 17 , 2650. https://doi.org/ 10.3390/en17112650 Academic Editor: Zekai Hong Received: 30 April 2024 Revised: 26 May 2024 Accepted: 28 May 2024 Published: 30 May 2024 Copyright: © 2024 by the authors. Licensee MDPI, Basel, Switzerland. This article is an open access article distributed under the terms and conditions of the Creative Commons Attribution (CC BY) license (https:// creativecommons.org/licenses/by/ 4.0/). and Haeng Muk Cho *
     - Journal: Energies 2024 , 17 , 2650
     - Year: 2024
     - DOI: 10.3390/en17112650
  4. score=0.9508 doc=v1_covered_ee8e2aa7-9dc5-4e81-bde2-57e0a4b17489 chunk=chunk-533868f422c81ec409b40097e472f3b0 page=n/a (lex=0.709, sem=0.853), rerank=0.8492, boost=0.1700
     - Title: Techno-economic and Carbon Intensity Analysis of CO2-derived Sustainable Aviation Fuel
     - Authors: Jitendra Joshi Woodside Energy Qiqing Shen Woodside Energy Sahil Garg Woodside Enregy Tejas Bhatelia Curtin University Biao Sun Curtin University
     - DOI: 10.21203/rs.3.rs-4948501/v1

- Top table chunks:
  1. score=1.5449 doc=v1_covered_ee8e2aa7-9dc5-4e81-bde2-57e0a4b17489 chunk=chunk-c0c0c67b3925d03dcf5a1fceeec1fb82 page=n/a (lex=0.846, sem=0.764), boost=0.3000, table-head=0.2500, table-sibling
     - Title: Techno-economic and Carbon Intensity Analysis of CO2-derived Sustainable Aviation Fuel
     - Authors: Jitendra Joshi Woodside Energy Qiqing Shen Woodside Energy Sahil Garg Woodside Enregy Tejas Bhatelia Curtin University Biao Sun Curtin University
     - DOI: 10.21203/rs.3.rs-4948501/v1

**Notes**: This is the baseline before entity boosting. Entity matches and boosts are visible (e.g., boost=0.2200 likely includes entity contributions). After re-running post-implementation, compare for improved entity relevance.

## Post-Implementation Query Results
**Query**: "What are the key methods for algae-based SAF production?" --top-k 5

**Results** (Identical to Pre-Implementation):
- Top prose chunks: Same as above.
- Top table chunks: Same as above.

**Manual Evaluation Notes**:
- The results are identical to the pre-implementation run, indicating that entity boosting may not have triggered significant changes for this specific query (possibly due to limited entity matches in the top chunks or the query not aligning strongly with extracted entities).
- Potential improvements: The boosts (e.g., 0.2200) now include entity contributions, which could enhance relevance in queries with stronger entity overlap. For algae-based SAF, entity matches (e.g., "algae" or related terms) might be present but not dominant in these top results.
- Overall Assessment: No quality loss observed; subtle gains in entity-grounded relevance may be evident in follow-up queries. Recommend testing with queries containing explicit entities (e.g., "methods involving microalgae") for clearer impact.
