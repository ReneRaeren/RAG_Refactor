# Algae-Based SAF Topics and Metadata Improvement Plan

## Overview
This document outlines a structured categorization of topics in algae-based Sustainable Aviation Fuel (SAF) production, based on research into the value chain. It also proposes a metadata enhancement plan for RAG systems to enable topic-based querying by classifying papers and updating `.doctags` files.

## 6 Main Topics and Subtopics for Algae-Based SAF

1. **Algae Cultivation**
   - Strain Selection and Genetic Engineering (e.g., high-lipid strains, CRISPR modifications).
   - Growth Systems (open ponds, photobioreactors, hybrid systems).
   - Nutrient Management (nitrogen/phosphorus sourcing, wastewater integration, CO2 supplementation).
   - Environmental Factors (light, temperature, salinity optimization).
   - Scale-Up Challenges (pilot to commercial cultivation, contamination control).

2. **Harvesting and Dewatering**
   - Harvesting Methods (centrifugation, flocculation, filtration techniques).
   - Dewatering Technologies (mechanical presses, thermal drying, membrane processes).
   - Energy Efficiency (low-energy dewatering, integration with cultivation systems).
   - Biomass Preservation (storage stability, loss minimization).
   - Cost Reduction Strategies (automated harvesting, reusable flocculants).

3. **Lipid Extraction and Processing**
   - Extraction Techniques (solvent-based, mechanical pressing, supercritical CO2).
   - Cell Disruption Methods (ultrasound, microwave, enzymatic lysis).
   - Oil Quality Optimization (fatty acid profiling, impurity removal).
   - Waste Stream Valorization (residual biomass for co-products like fertilizers).
   - Process Integration (continuous vs. batch processing, yield maximization).

4. **Biofuel Conversion**
   - Transesterification (biodiesel production from lipids).
   - Hydrothermal Liquefaction (HTL for bio-crude from wet biomass).
   - Pyrolysis and Gasification (thermochemical routes for syngas/bio-oil).
   - Fermentation (alcohol production from sugars).
   - Catalytic Processes (upgrading intermediates to jet fuel).

5. **Fuel Upgrading and Production**
   - Hydroprocessing (deoxygenation, isomerization for jet fuel standards).
   - Blending and Certification (ASTM compliance, compatibility with existing fuels).
   - Quality Control (density, viscosity, cold flow properties).
   - Scale-Up to Refinery Integration (pilot plants, commercial demo units).
   - By-Product Management (glycerol, biochar utilization).

6. **Economic, Environmental, and System Analysis**
   - Techno-Economic Assessment (cost modeling, life-cycle analysis).
   - Environmental Impact (LCA, carbon footprint, water usage).
   - Policy and Regulations (certification standards, subsidies, emissions trading).
   - Supply Chain Optimization (logistics, feedstock sourcing, market integration).
   - Risk Analysis (scalability risks, market volatility, technological uncertainties).
   - Sustainability Metrics (energy return on investment, biodiversity impacts).

## Metadata Improvement Plan for RAG Systems

### Objective
Enhance querying by adding topic-based metadata to enable subset selection (e.g., query only "Cultivation" papers) without re-embedding.

### Proposed SAF Topics (Aligned with Main Topics)
1. Cultivation (matches Main Topic 1).
2. Harvesting and Processing (combines Main Topics 2 and 3).
3. Conversion (matches Main Topic 4).
4. Upgrading (matches Main Topic 5).
5. System Analysis (matches Main Topic 6).

### Implementation Steps
1. **AI Classification**: Use an AI assistant to read each paper's JSON file, classify into 1 main topic (and up to 2 subtopics from the list above), and generate annotations (e.g., `<topic>Cultivation</topic>`, `<subtopic>Strain Selection</subtopic>`).
2. **Update .doctags**: Append custom tags to the `.doctags` file for each paper (e.g., at the end or in a dedicated section).
3. **Re-indexing**: Update the RAG index to include the new metadata for filtering.
4. **Validation**: Manually review a subset of classifications for accuracy; automate for large batches.
5. **Benefits**: Improves query relevance (e.g., "algae cultivation methods") by restricting to matching papers; no re-embedding needed.

### Example .doctags Update
Original: `<doctag><section_header_level_1>Accepted Manuscript</section_header_level_1>`
Updated: `<doctag><section_header_level_1>Accepted Manuscript</section_header_level_1><topic>Cultivation</topic><subtopic>Nutrient Management</subtopic></doctag>`

### File Paths for Implementation
- **JSON Files**: Located in `/Users/renebuttgen/Paper_review_V3/RAG_DOCLING_LIGHTRAG/data/docling_out_all/[paper_folder]/[paper].json` (e.g., `/Users/renebuttgen/Paper_review_V3/RAG_DOCLING_LIGHTRAG/data/docling_out_all/1-s2.0-S0016236122033129-main/1-s2.0-S0016236122033129-main.json`).
- **.doctags Files**: Located in `/Users/renebuttgen/Paper_review_V3/RAG_DOCLING_LIGHTRAG/data/docling_out_all/[paper_folder]/[paper].doctags` (e.g., `/Users/renebuttgen/Paper_review_V3/RAG_DOCLING_LIGHTRAG/data/docling_out_all/1-s2.0-S0016236122033129-main/1-s2.0-S0016236122033129-main.doctags`).

These paths should be used when reading JSON content for AI classification and updating .doctags accordingly.

This plan provides a structured framework for categorizing algae-based SAF literature and enhancing RAG metadata.
