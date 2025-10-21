#!/bin/bash
# Citation Query Batch Execution Script
# Generated: 2025-10-19

cd /Users/renebuttgen/Paper_review_V3/RAG_DOCLING_LIGHTRAG
OUTPUT_DIR="query_working_dir/citation_queries_20251019"

# Standard query parameters
INITIAL_K=100
TOP_K=15
TOP_K_TABLES=10
SKIP_LLM="--skip-llm"

echo "Starting citation query batch execution..."
echo "Output directory: ${OUTPUT_DIR}"
echo ""

# Phase 1: High-Priority MFSP Queries

echo "=== Phase 1: MFSP Queries ==="

# MFSP-A1-02
echo "[1/27] Running MFSP-A1-02..."
python scripts/query_local_rag.py \
  "What are the techno-economic assessment results for wastewater-grown microalgae via hydrothermal liquefaction to jet fuel, specifically for systems co-located with municipal wastewater treatment facilities?" \
  --initial-k ${INITIAL_K} --top-k ${TOP_K} --top-k-tables ${TOP_K_TABLES} \
  --log "${OUTPUT_DIR}/MFSP-A1-02" ${SKIP_LLM} 2>&1 | tail -2

# MFSP-A1-03
echo "[2/27] Running MFSP-A1-03..."
python scripts/query_local_rag.py \
  "How do tipping-fee credits (USD 50-200 per tonne) and biogas availability impact the minimum fuel selling price for algae HTL-to-SAF pathways at wastewater treatment plants?" \
  --initial-k ${INITIAL_K} --top-k ${TOP_K} --top-k-tables ${TOP_K_TABLES} \
  --log "${OUTPUT_DIR}/MFSP-A1-03" ${SKIP_LLM} 2>&1 | tail -2

# MFSP-A2-01
echo "[3/27] Running MFSP-A2-01..."
python scripts/query_local_rag.py \
  "What is the techno-economic analysis of hydrogen production from hydrothermal liquefaction aqueous phase via catalytic hydrothermal gasification (CHG) or supercritical water gasification? Include capital costs and hydrogen production costs." \
  --initial-k ${INITIAL_K} --top-k ${TOP_K} --top-k-tables ${TOP_K_TABLES} \
  --log "${OUTPUT_DIR}/MFSP-A2-01" ${SKIP_LLM} 2>&1 | tail -2

# MFSP-A2-02
echo "[4/27] Running MFSP-A2-02..."
python scripts/query_local_rag.py \
  "What are the production costs for sustainable aviation fuel from algae HTL when using renewable electrolysis for hydrogen supply? Include SOEC (solid oxide electrolysis) or PEM electrolysis configurations." \
  --initial-k ${INITIAL_K} --top-k ${TOP_K} --top-k-tables ${TOP_K_TABLES} \
  --log "${OUTPUT_DIR}/MFSP-A2-02" ${SKIP_LLM} 2>&1 | tail -2

# MFSP-A2-03
echo "[5/27] Running MFSP-A2-03..."
python scripts/query_local_rag.py \
  "What are the capital cost estimates for standalone algae-to-SAF biorefineries with integrated HTL, upgrading, and hydrogen production via CHG or electrolysis? Scale: 10-100 million liters per year." \
  --initial-k ${INITIAL_K} --top-k ${TOP_K} --top-k-tables ${TOP_K_TABLES} \
  --log "${OUTPUT_DIR}/MFSP-A2-03" ${SKIP_LLM} 2>&1 | tail -2

# MFSP-A3-01
echo "[6/27] Running MFSP-A3-01..."
python scripts/query_local_rag.py \
  "What is the minimum fuel selling price for algae biocrude co-processing in petroleum refineries? Include studies on blending HTL biocrude with crude oil for hydrotreating." \
  --initial-k ${INITIAL_K} --top-k ${TOP_K} --top-k-tables ${TOP_K_TABLES} \
  --log "${OUTPUT_DIR}/MFSP-A3-01" ${SKIP_LLM} 2>&1 | tail -2

# MFSP-A4-01
echo "[7/27] Running MFSP-A4-01..."
python scripts/query_local_rag.py \
  "What is the minimum fuel selling price for SAF from open-pond microalgae cultivation via HTL when hydrogen is supplied by variable renewable electrolysis with grid backup?" \
  --initial-k ${INITIAL_K} --top-k ${TOP_K} --top-k-tables ${TOP_K_TABLES} \
  --log "${OUTPUT_DIR}/MFSP-A4-01" ${SKIP_LLM} 2>&1 | tail -2

echo ""
echo "=== Phase 1: Carbon Intensity Queries ==="

# CI-A1-01
echo "[8/27] Running CI-A1-01..."
python scripts/query_local_rag.py \
  "What is the lifecycle carbon intensity (LCA, g CO₂e per MJ) for SAF produced from wastewater-grown algae via HTL when hydrogen is sourced from biogas reforming at the WWTP?" \
  --initial-k ${INITIAL_K} --top-k ${TOP_K} --top-k-tables ${TOP_K_TABLES} \
  --log "${OUTPUT_DIR}/CI-A1-01" ${SKIP_LLM} 2>&1 | tail -2

# CI-A2-01
echo "[9/27] Running CI-A2-01..."
python scripts/query_local_rag.py \
  "What is the lifecycle carbon intensity for SAF from algae HTL when hydrogen is produced via renewable electrolysis (wind, solar, hydro)? Include electricity carbon intensity impacts." \
  --initial-k ${INITIAL_K} --top-k ${TOP_K} --top-k-tables ${TOP_K_TABLES} \
  --log "${OUTPUT_DIR}/CI-A2-01" ${SKIP_LLM} 2>&1 | tail -2

# CI-A2-02
echo "[10/27] Running CI-A2-02..."
python scripts/query_local_rag.py \
  "What is the carbon intensity of hydrogen produced from HTL aqueous phase via catalytic hydrothermal gasification (CHG)? Include methane/CO₂ product distribution and biogenic carbon accounting." \
  --initial-k ${INITIAL_K} --top-k ${TOP_K} --top-k-tables ${TOP_K_TABLES} \
  --log "${OUTPUT_DIR}/CI-A2-02" ${SKIP_LLM} 2>&1 | tail -2

# CI-A3-01
echo "[11/27] Running CI-A3-01..."
python scripts/query_local_rag.py \
  "What is the lifecycle carbon intensity for SAF when algae biocrude is co-processed with petroleum crude in refineries? Include co-product allocation methodologies (displacement, energy, mass)." \
  --initial-k ${INITIAL_K} --top-k ${TOP_K} --top-k-tables ${TOP_K_TABLES} \
  --log "${OUTPUT_DIR}/CI-A3-01" ${SKIP_LLM} 2>&1 | tail -2

# CI-A4-01
echo "[12/27] Running CI-A4-01..."
python scripts/query_local_rag.py \
  "What is the lifecycle carbon intensity for SAF from open-pond algae cultivation when grid electricity carbon intensity varies from 50-500 g CO₂e/kWh for electrolytic hydrogen production?" \
  --initial-k ${INITIAL_K} --top-k ${TOP_K} --top-k-tables ${TOP_K_TABLES} \
  --log "${OUTPUT_DIR}/CI-A4-01" ${SKIP_LLM} 2>&1 | tail -2

echo ""
echo "=== Phase 2: Technology Gap Queries ==="

# GAP-A1-02
echo "[13/27] Running GAP-A1-02..."
python scripts/query_local_rag.py \
  "What are the catalyst durability challenges for hydrotreating algae biocrude with high nitrogen content (5-7 wt%)? Include HDN catalyst deactivation rates and guard bed requirements." \
  --initial-k ${INITIAL_K} --top-k ${TOP_K} --top-k-tables ${TOP_K_TABLES} \
  --log "${OUTPUT_DIR}/GAP-A1-02" ${SKIP_LLM} 2>&1 | tail -2

# GAP-A1-03
echo "[14/27] Running GAP-A1-03..."
python scripts/query_local_rag.py \
  "What is the efficiency of hydrogen production from wastewater biogas via steam reforming and water-gas shift? Include methane conversion, H₂ yield, and purification requirements." \
  --initial-k ${INITIAL_K} --top-k ${TOP_K} --top-k-tables ${TOP_K_TABLES} \
  --log "${OUTPUT_DIR}/GAP-A1-03" ${SKIP_LLM} 2>&1 | tail -2

# GAP-A2-01
echo "[15/27] Running GAP-A2-01..."
python scripts/query_local_rag.py \
  "What are the catalyst stability and deactivation issues for catalytic hydrothermal gasification of HTL aqueous phase? Include sulfur, nitrogen, and phenolic compound poisoning." \
  --initial-k ${INITIAL_K} --top-k ${TOP_K} --top-k-tables ${TOP_K_TABLES} \
  --log "${OUTPUT_DIR}/GAP-A2-01" ${SKIP_LLM} 2>&1 | tail -2

# GAP-A3-01
echo "[16/27] Running GAP-A3-01..."
python scripts/query_local_rag.py \
  "What are the maximum blending ratios for algae HTL biocrude with petroleum crude oil in refinery hydrotreating units without catalyst performance degradation?" \
  --initial-k ${INITIAL_K} --top-k ${TOP_K} --top-k-tables ${TOP_K_TABLES} \
  --log "${OUTPUT_DIR}/GAP-A3-01" ${SKIP_LLM} 2>&1 | tail -2

# GAP-A4-01
echo "[17/27] Running GAP-A4-01..."
python scripts/query_local_rag.py \
  "What are the strain robustness and contamination control strategies for open-pond microalgae cultivation? Include grazer management, competitor species control, and crash prevention." \
  --initial-k ${INITIAL_K} --top-k ${TOP_K} --top-k-tables ${TOP_K_TABLES} \
  --log "${OUTPUT_DIR}/GAP-A4-01" ${SKIP_LLM} 2>&1 | tail -2

# TRL-01
echo "[18/27] Running TRL-01..."
python scripts/query_local_rag.py \
  "What is the current technology readiness level (TRL) for algae hydrothermal liquefaction to aviation fuel? Include pilot-scale demonstrations and commercial projects." \
  --initial-k ${INITIAL_K} --top-k ${TOP_K} --top-k-tables ${TOP_K_TABLES} \
  --log "${OUTPUT_DIR}/TRL-01" ${SKIP_LLM} 2>&1 | tail -2

# CONFIG-01
echo "[19/27] Running CONFIG-01..."
python scripts/query_local_rag.py \
  "What are the existing or planned projects integrating microalgae cultivation with wastewater treatment plants for biofuel production via hydrothermal liquefaction?" \
  --initial-k ${INITIAL_K} --top-k ${TOP_K} --top-k-tables ${TOP_K_TABLES} \
  --log "${OUTPUT_DIR}/CONFIG-01" ${SKIP_LLM} 2>&1 | tail -2

# CONFIG-02
echo "[20/27] Running CONFIG-02..."
python scripts/query_local_rag.py \
  "What are the standalone algae biorefinery concepts with integrated HTL, aqueous phase gasification for hydrogen, and renewable electrolysis? Include SUSTEPS, FUELGAE, COCPIT project configurations." \
  --initial-k ${INITIAL_K} --top-k ${TOP_K} --top-k-tables ${TOP_K_TABLES} \
  --log "${OUTPUT_DIR}/CONFIG-02" ${SKIP_LLM} 2>&1 | tail -2

echo ""
echo "=== Phase 3: Quantitative Cross-Linkage Queries ==="

# LINK-01
echo "[21/27] Running LINK-01..."
python scripts/query_local_rag.py \
  "What is the relationship between microalgae biomass protein content and HTL biocrude nitrogen content? Include quantitative correlations or predictive models." \
  --initial-k ${INITIAL_K} --top-k ${TOP_K} --top-k-tables ${TOP_K_TABLES} \
  --log "${OUTPUT_DIR}/LINK-01" ${SKIP_LLM} 2>&1 | tail -2

# LINK-02
echo "[22/27] Running LINK-02..."
python scripts/query_local_rag.py \
  "What is the hydrogen consumption for hydrodenitrogenation (HDN) of algae biocrude as a function of nitrogen content (wt%)? Include HDN severity and catalyst requirements." \
  --initial-k ${INITIAL_K} --top-k ${TOP_K} --top-k-tables ${TOP_K_TABLES} \
  --log "${OUTPUT_DIR}/LINK-02" ${SKIP_LLM} 2>&1 | tail -2

# LINK-03
echo "[23/27] Running LINK-03..."
python scripts/query_local_rag.py \
  "How does hydrogen cost (USD per kg H₂) impact the minimum fuel selling price (MFSP) for algae HTL-to-SAF? Include sensitivity analyses and cost breakdowns." \
  --initial-k ${INITIAL_K} --top-k ${TOP_K} --top-k-tables ${TOP_K_TABLES} \
  --log "${OUTPUT_DIR}/LINK-03" ${SKIP_LLM} 2>&1 | tail -2

# LINK-04
echo "[24/27] Running LINK-04..."
python scripts/query_local_rag.py \
  "What is the trade-off between aqueous phase recycling for nutrient recovery versus valorization for hydrogen production in algae HTL systems? Include quantitative analyses of circularity vs. H₂ autonomy." \
  --initial-k ${INITIAL_K} --top-k ${TOP_K} --top-k-tables ${TOP_K_TABLES} \
  --log "${OUTPUT_DIR}/LINK-04" ${SKIP_LLM} 2>&1 | tail -2

# LINK-05
echo "[25/27] Running LINK-05..."
python scripts/query_local_rag.py \
  "How does algae biomass ash content affect HTL biocrude yield and downstream catalyst lifetime in hydrotreating? Include quantitative relationships and guard bed requirements." \
  --initial-k ${INITIAL_K} --top-k ${TOP_K} --top-k-tables ${TOP_K_TABLES} \
  --log "${OUTPUT_DIR}/LINK-05" ${SKIP_LLM} 2>&1 | tail -2

echo ""
echo "=== Phase 4: Additional Enhancement Queries ==="

# MISC-01
echo "[26/27] Running MISC-01..."
python scripts/query_local_rag.py \
  "What are the different deployment models or business models for algae-to-SAF production? Include wastewater integration, refinery partnerships, and standalone biorefinery concepts." \
  --initial-k ${INITIAL_K} --top-k ${TOP_K} --top-k-tables ${TOP_K_TABLES} \
  --log "${OUTPUT_DIR}/MISC-01" ${SKIP_LLM} 2>&1 | tail -2

# MISC-02
echo "[27/27] Running MISC-02..."
python scripts/query_local_rag.py \
  "How do upstream algae cultivation choices (strain, nutrient source, cultivation system) impact downstream HTL biocrude properties and upgrading requirements?" \
  --initial-k ${INITIAL_K} --top-k ${TOP_K} --top-k-tables ${TOP_K_TABLES} \
  --log "${OUTPUT_DIR}/MISC-02" ${SKIP_LLM} 2>&1 | tail -2

# MISC-03 (skipping as it's policy-focused and may not be in corpus)

echo ""
echo "=== Batch Execution Complete ==="
echo "Total queries executed: 27"
echo "Results saved to: ${OUTPUT_DIR}/"
echo ""
echo "Summary of output files:"
ls -lh "${OUTPUT_DIR}" | tail -20

