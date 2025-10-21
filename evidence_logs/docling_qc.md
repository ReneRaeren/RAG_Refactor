# Docling Quality Checks

- [ ] Verify table extraction accuracy for pilot PDFs.
- [ ] Record OCR anomalies and coordinate mismatches.
- [ ] Confirm multi-column layout fidelity.

## 2025-10-10 Spot Checks
- `1-s2.0-S0960852417313536-main` – headings, author block, and body text preserved with correct bounding boxes and page numbers in JSON/DocTags output.
- `1-s2.0-S0016236122033129-main` – multi-column article rendered with separate chunks per paragraph; provenance includes `coord_origin` + char spans; no OCR fields required.
