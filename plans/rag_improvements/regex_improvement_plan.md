# Regex Improvement Plan for Schema-Aware Retrieval

## Context

The current regex-based extraction approach in `query_local_rag.py` attempts to identify quantitative data (C, N, O, S, HHV) from scientific tables describing biocrude elemental composition. After analyzing 1617 and 1615 lines of retrieved table chunks from two separate queries, the following patterns and opportunities for improvement have been identified.

## Current Regex Limitations

The existing patterns are too rigid and miss many valid data points present in the tables. Analysis of the retrieved chunks reveals several systematic issues:

1. **Inflexible spacing and formatting**: Current patterns do not account for variable whitespace, line breaks within tables, or multi-column table layouts.
2. **Missing table-specific patterns**: Data often appears in table cells without explicit labels, relying on column headers for context.
3. **Unit variation not captured**: Multiple unit representations exist (wt%, wt.%, wt %, %, dry basis, etc.).
4. **Context-dependent values**: Many values appear without immediate property labels in dense table structures.
5. **Parenthetical and sub-column variations**: Error bars (±), ranges (-), and sub-column headers are common but not handled.

## Observed Data Patterns in Retrieved Tables

### Pattern Category 1: Inline Text with Explicit Labels

**Examples found:**
- `"Oxygen dry basis | wt. % | 22.56"` (energies-17-01437)
- `"Carbon dry basis | wt. % | 55.87"` (energies-17-01437)
- `"Nitrogen (wt%) | 0.64 | ± | 0.02"` (summers_2024)
- `"Sulfur (wt%) | | 0.040 |"` (summers_2024)
- `"HHV (MJ/kg) | 38.37 | ± | 0.14"` (summers_2024)
- `"improved higher heating value of 44.9 MJ/kg"` (Jena_2022)
- `"energy density of 45.3 MJ kg -1"` (Jena_2022)
- `"oxygen content (22.56 wt. %)"` (energies-17-01437)
- `"nitrogen content of 4.4 wt %"` (roberts-et-al-2013)
- `"N content of spirulina oil was the highest (6.5 wt%)"` (processes-10-00207)

**Key observations:**
- Property names may be followed by unit in parentheses, then colon/equals, then value.
- Property may appear with inline text like "content", "value", "amount".
- Table cells use pipe separators (`|`) extensively.
- Error bars with `±` are very common and should be captured separately or ignored.
- Units can be: `wt%`, `wt.%`, `wt %`, `%`, `MJ/kg`, `MJ kg -1`, `MJ.kg - 1`.

### Pattern Category 2: Table Column Headers with Values Below

**Examples found:**
```
| C | H | N | O | HHV (MJ kg - 1 ) |
| 78.7 | 10.1 | 4.4 | 5.5 | 39.0 |
```

```
| Elemental composition (wt. %) | Elemental composition (wt. %) | ...
| C | H | N | O |
| 75.0 ± 0.3 | 10.4 ± 0.1 | 7.7 ± 0.1 | 6.9 ± 0.3 |
```

```
| Carbon (wt%) | Hydrogen (wt%) | Nitrogen (wt%) | Oxygen (wt%) | Sulfur (wt%) | HHV (MJ/kg) |
| 75.57 | ± | 0.23 | 75.44 | ± | 0.07 | ...
```

**Key observations:**
- Single-letter abbreviations (C, H, N, O, S) are extremely common as column headers.
- Values appear in cells below, often with `±` and error values in adjacent cells.
- Headers may span multiple rows with parent headers like "Elemental composition (wt. %)".
- The context (unit and property) is in the header, not next to each value.

### Pattern Category 3: Abbreviated Property Names in Tables

**Examples found:**
```
| %C | %H | %N | %O | HHV (MJ kg - 1 ) |
| 68.3 | 8.5 | 9.1 | 14.1 | 32.7 |
```

```
| C% | 74.0±0.7 |
| N % | 3.8±0.1 |
| H, % | 10.5±0.4 |
| O, % | 11.4 |
| S, % | 0.3±0.04 |
```

**Key observations:**
- Percent symbols may precede or follow the element symbol.
- Values may be directly concatenated with `±` and error (e.g., `74.0±0.7`).
- Comma and space variations after element symbols.

### Pattern Category 4: Full Property Names with Various Formats

**Examples found:**
- `"Carbon, wt.% dry | 49.7"` (1-s2.0-S2211926413000878-main)
- `"Nitrogen, wt.% dry | 5.8"` (1-s2.0-S2211926413000878-main)
- `"Oxygen, wt.% dry | 26.7"` (1-s2.0-S2211926413000878-main)
- `"Sulfur, wt.% dry | 1.0"` (1-s2.0-S2211926413000878-main)
- `"C Content (wt.%)"` (energies-15-01306)
- `"N Content (wt.%)"` (energies-15-01306)
- `"O Content (wt.%)"` (energies-15-01306)

**Key observations:**
- Full element names often appear with "Content", "content", or standalone.
- "dry basis", "dry", "wt.% dry" are common qualifiers.
- Case variations exist (Carbon vs carbon, Nitrogen vs nitrogen).

### Pattern Category 5: Context-Rich Prose Descriptions

**Examples found:**
- `"there was a 60% reduction in nitrogen whereas a 85% reduction was found for oxygen content"` (Jena_2022)
- `"77.9-80.9% carbon, 9.4-10.8% hydrogen, 2.7-3.2% nitrogen, 5-9.2% oxygen, and an energy density of 38.2-42.1 MJ kg -1"` (Jena_2022)
- `"maximum amount of C (78.6 wt%) and H (9.4 wt%) contents with a HHV of 38.7 MJ-kg -1"` (Jena_2022)
- `"characterized by an energy density of 45.3 MJ kg -1"` (Jena_2022)
- `"elemental weight percent composition of 78.7% carbon, 10.1% hydrogen, 4.4% nitrogen, and 5.5% oxygen and an energy content of 39 MJ/kg"` (roberts-et-al-2013)

**Key observations:**
- Values are embedded in narrative text.
- Property names are often full words (carbon, nitrogen, oxygen, sulfur).
- Multiple values often listed in sequence with "and".
- "content", "composition", "amount" are common qualifiers.

### Pattern Category 6: Special Notations and Edge Cases

**Examples found:**
- `"S˂0.1"` (less-than notation) (Matayeva_2023)
- `"Sulfur, wt ppm | 149"` (ppm instead of wt%) (hansen-et-al-2025)
- `"N wt.% | S wt.% | Protein wt.%"` (multi-property headers) (obeid2019)
- `"C (wt%) | 68.2"` (s13399-020-00795-x)
- `"O (wt%) | 16.5"` (s13399-020-00795-x)
- Ranges: `"2.62 - 7.61"`, `"77.9-80.9%"`, `"38.2-42.1 MJ kg -1"`
- Values with text qualifiers: `"<0.5"`, `"˂0.1"`, `"ND"` (not detected), `"NA"` (not available)

**Key observations:**
- Less-than symbols (`<`, `˂`) indicate trace amounts.
- Parts-per-million (ppm) is used for sulfur in some contexts.
- Range values with hyphens are common.
- Special values (ND, NA, <LOD) should be skipped.

### Pattern Category 7: Superscripts and Special Characters

**Examples found:**
- `"MJ kg -1"`, `"MJ kg - 1"`, `"MJ.kg - 1"`, `"MJ-kg -1"` (superscript -1)
- `"wt. %"`, `"wt.%"`, `"wt %"`, `"%"`, `"% wt"`
- Unicode characters for fractions and superscripts may appear.

## Improved Regex Strategy

### Strategy 1: Multi-Pattern Approach per Property

For each property (C, N, O, S, HHV), define multiple complementary patterns that capture different formatting styles:

1. **Inline labeled pattern**: `Property[\s(]*(?:content|wt[.\s]?%|%)[\s)]*[:=]?\s*(\d+\.?\d*)`
2. **Abbreviated table pattern**: `[|]\s*([CNOSs])\s*[|].*?[|]\s*(\d+\.?\d*)\s*[|]`
3. **Percent-prefixed pattern**: `%([CNOS])\s*[|]?\s*(\d+\.?\d*)`
4. **Percent-suffixed pattern**: `([CNOS])\s*%\s*[|]?\s*(\d+\.?\d*)`
5. **Parenthetical unit pattern**: `(Carbon|Nitrogen|Oxygen|Sulfur|HHV)\s*\((?:wt[.\s]?%|MJ[/\s.-]*kg[^)]*)\)\s*[|]?\s*(\d+\.?\d*)`
6. **Narrative extraction pattern**: `(\d+\.?\d*)\s*(?:wt[.\s]?%|%)?\s*(carbon|nitrogen|oxygen|sulfur)`

### Strategy 2: Two-Pass Extraction

**Pass 1: Table Structure Recognition**
- Detect column headers containing property names (C, H, N, O, S, HHV).
- Map column positions to properties.
- Extract numeric values from cells in those columns within the next 5-10 lines.

**Pass 2: Inline and Prose Extraction**
- Apply flexible regex patterns to extract labeled values from prose.
- Cross-validate extracted values for reasonableness (e.g., wt% should be 0-100, HHV should be 10-50 MJ/kg).

### Strategy 3: Unit Normalization

Define a unit normalization function that handles:
- `wt%`, `wt.%`, `wt %`, `%`, `% wt`, `wt. %` → all map to `wt%`
- `MJ/kg`, `MJ kg -1`, `MJ kg-1`, `MJ.kg - 1`, `MJ-kg -1` → all map to `MJ/kg`
- `ppm` remains as `ppm` (requires conversion to wt% if needed: 10000 ppm ≈ 1 wt%)

### Strategy 4: Context-Aware Extraction

Implement a sliding window approach:
1. For each line, check if it contains table structure markers (`|`).
2. If yes, parse as table row; look for column headers in preceding lines.
3. If no, apply prose extraction patterns.
4. For numeric values without units, infer unit from context (header row, previous values).

## Proposed Regex Patterns (Detailed)

### Carbon (C)

```python
carbon_patterns = [
    # Inline with full name and unit
    re.compile(r"(?:Carbon|carbon)\s*(?:\((?:wt[.\s]?%|%)\))?\s*[:=]?\s*(\d{1,3}\.\d+)", re.IGNORECASE),
    # Table cell: | C | ... | value |
    re.compile(r"\|\s*C\s*\|.*?\|\s*(\d{1,3}\.\d+)\s*(?:\||±)", re.IGNORECASE),
    # Percent prefix/suffix: C% or %C
    re.compile(r"[CNOSHcnosh]\s*%\s*\|?\s*(\d{1,3}\.\d+)", re.IGNORECASE),
    re.compile(r"%\s*C\s*\|?\s*(\d{1,3}\.\d+)", re.IGNORECASE),
    # Prose: "78.7% carbon" or "carbon, 78.7%"
    re.compile(r"(\d{1,3}\.\d+)\s*(?:wt[.\s]?%|%)\s+(?:carbon|C(?:\s|,|$))", re.IGNORECASE),
    re.compile(r"(?:carbon|C)\s*[,:]?\s*(\d{1,3}\.\d+)\s*(?:wt[.\s]?%|%)", re.IGNORECASE),
    # Table with dry basis: "Carbon, wt.% dry | 49.7"
    re.compile(r"(?:Carbon|carbon)\s*,?\s*wt[.\s]?%\s*(?:dry)?\s*\|?\s*(\d{1,3}\.\d+)", re.IGNORECASE),
]
```

### Nitrogen (N)

```python
nitrogen_patterns = [
    # Inline with full name
    re.compile(r"(?:Nitrogen|nitrogen|N(?:\s|-)content)\s*(?:\((?:wt[.\s]?%|%)\))?\s*[:=]?\s*(\d+\.?\d*)", re.IGNORECASE),
    # Table cell
    re.compile(r"\|\s*N\s*\|.*?\|\s*(\d+\.?\d*)\s*(?:\||±)", re.IGNORECASE),
    # Abbreviated forms
    re.compile(r"N\s*%\s*\|?\s*(\d+\.?\d*)", re.IGNORECASE),
    re.compile(r"%\s*N\s*\|?\s*(\d+\.?\d*)", re.IGNORECASE),
    # Prose patterns
    re.compile(r"(\d+\.?\d*)\s*(?:wt[.\s]?%|%)\s+(?:nitrogen|N(?:\s|,|$))", re.IGNORECASE),
    re.compile(r"(?:nitrogen|N)\s*[,:]?\s*(\d+\.?\d*)\s*(?:wt[.\s]?%|%)", re.IGNORECASE),
    # With "content"
    re.compile(r"(?:nitrogen|N)\s+content\s*(?:of|was|is)?\s*(\d+\.?\d*)\s*(?:wt[.\s]?%|%)", re.IGNORECASE),
]
```

### Oxygen (O)

```python
oxygen_patterns = [
    # Inline with full name
    re.compile(r"(?:Oxygen|oxygen|O(?:\s|-)content)\s*(?:\((?:wt[.\s]?%|%)\))?\s*[:=]?\s*(\d+\.?\d*)", re.IGNORECASE),
    # Table cell (note: need to avoid confusion with "Oil" or other O-starting words)
    re.compile(r"\|\s*O\s*\|.*?\|\s*(\d+\.?\d*)\s*(?:\||±)", re.IGNORECASE),
    # Abbreviated forms
    re.compile(r"O\s*%\s*\|?\s*(\d+\.?\d*)", re.IGNORECASE),
    re.compile(r"%\s*O\s*\|?\s*(\d+\.?\d*)", re.IGNORECASE),
    # Prose patterns
    re.compile(r"(\d+\.?\d*)\s*(?:wt[.\s]?%|%)\s+(?:oxygen|O(?:\s|,|$))", re.IGNORECASE),
    re.compile(r"(?:oxygen|O)\s*[,:]?\s*(\d+\.?\d*)\s*(?:wt[.\s]?%|%)", re.IGNORECASE),
    # "oxygen content of X%" or "X% oxygen"
    re.compile(r"oxygen\s+content\s+(?:of|was|is)?\s*(\d+\.?\d*)\s*(?:wt[.\s]?%|%)", re.IGNORECASE),
    # "Oxygen dry basis"
    re.compile(r"(?:Oxygen|oxygen)\s+(?:dry\s+basis|dry)?\s*\|?\s*(?:wt[.\s]?%)?\s*\|?\s*(\d+\.?\d*)", re.IGNORECASE),
]
```

### Sulfur (S)

```python
sulfur_patterns = [
    # Inline with full name
    re.compile(r"(?:Sulfur|sulphur|sulfur|S(?:\s|-)content)\s*(?:\((?:wt[.\s]?%|%|wppm|ppm)\))?\s*[:=]?\s*(\d+\.?\d*)", re.IGNORECASE),
    # Table cell
    re.compile(r"\|\s*S\s*\|.*?\|\s*(\d+\.?\d*)\s*(?:\||±)", re.IGNORECASE),
    # Abbreviated forms
    re.compile(r"S\s*%\s*\|?\s*(\d+\.?\d*)", re.IGNORECASE),
    re.compile(r"%\s*S\s*\|?\s*(\d+\.?\d*)", re.IGNORECASE),
    # Prose patterns
    re.compile(r"(\d+\.?\d*)\s*(?:wt[.\s]?%|%)\s+(?:sulfur|sulphur|S(?:\s|,|$))", re.IGNORECASE),
    re.compile(r"(?:sulfur|sulphur|S)\s*[,:]?\s*(\d+\.?\d*)\s*(?:wt[.\s]?%|%)", re.IGNORECASE),
    # Special case: "Sulphur dry basis | wppm | 1508"
    re.compile(r"(?:Sulfur|sulphur)\s+dry\s+basis\s*\|?\s*wppm\s*\|?\s*(\d+)", re.IGNORECASE),
]
```

### Higher Heating Value (HHV)

```python
hhv_patterns = [
    # Standard inline: "HHV (MJ/kg) | 38.37"
    re.compile(r"HHV\s*\((?:MJ[/\s.-]*kg)\)\s*\|?\s*(\d+\.?\d*)", re.IGNORECASE),
    # Without parentheses: "HHV, MJ/kg | 35.6"
    re.compile(r"HHV\s*,?\s*MJ[/\s.-]*kg[^0-9]*(\d+\.?\d*)", re.IGNORECASE),
    # Prose: "HHV of 44.9 MJ/kg", "energy content of 39 MJ/kg", "higher heating value of 44.9 MJ/kg"
    re.compile(r"(?:HHV|higher heating value|heating value|energy content|energy density)\s+(?:of|is|was|=)?\s*(\d+\.?\d*)\s*MJ", re.IGNORECASE),
    # Table with unit in header: "HHV (MJ kg - 1 )" then value in cell
    re.compile(r"HHV\s*\([^)]*MJ[^)]*\).*?\|?\s*(\d+\.?\d*)", re.IGNORECASE),
    # Abbreviated: "HHV= 35.6"
    re.compile(r"HHV\s*[:=]\s*(\d+\.?\d*)", re.IGNORECASE),
]
```

## Implementation Plan

### Step 1: Refactor `regex_based_extraction` Function

Replace the current single-pattern-per-property approach with a multi-pattern list for each property. Process patterns in order of specificity (most specific first) to avoid false positives.

```python
def regex_based_extraction(text: str) -> List[QuantitativeResult]:
    """
    Extracts quantitative data from text using comprehensive multi-pattern regex.
    Patterns are organized by property and applied in order of specificity.
    """
    results = []
    
    # Define all pattern groups
    property_patterns = {
        "Carbon": {
            "unit": "wt%",
            "measurement_type": "Elemental Analysis",
            "patterns": carbon_patterns,  # As defined above
        },
        "Nitrogen": {
            "unit": "wt%",
            "measurement_type": "Elemental Analysis",
            "patterns": nitrogen_patterns,
        },
        "Oxygen": {
            "unit": "wt%",
            "measurement_type": "Elemental Analysis",
            "patterns": oxygen_patterns,
        },
        "Sulfur": {
            "unit": "wt%",
            "measurement_type": "Elemental Analysis",
            "patterns": sulfur_patterns,
        },
        "HHV": {
            "unit": "MJ/kg",
            "measurement_type": "Energy Content",
            "patterns": hhv_patterns,
        },
    }
    
    for prop_name, config in property_patterns.items():
        for pattern in config["patterns"]:
            matches = pattern.findall(text)
            for match in matches:
                # Extract numeric value (handle tuple returns from groups)
                value_str = match if isinstance(match, str) else match[0]
                try:
                    value = float(value_str)
                    # Validation: skip unreasonable values
                    if prop_name == "HHV" and not (10 <= value <= 50):
                        continue
                    if prop_name in ["Carbon", "Nitrogen", "Oxygen", "Sulfur"] and not (0 <= value <= 100):
                        continue
                    
                    # Check for duplicates
                    if not any(
                        r.property_name == prop_name and abs(r.value - value) < 0.01
                        for r in results
                    ):
                        results.append(
                            QuantitativeResult(
                                measurement_type=config["measurement_type"],
                                property_name=prop_name,
                                value=value,
                                unit=config["unit"],
                            )
                        )
                except (ValueError, ValidationError):
                    continue
    
    return results
```

### Step 2: Add Table Structure Parser (Optional Enhancement)

For future iterations, implement a dedicated table parser that:
1. Detects table boundaries (sequences of lines with `|` characters).
2. Identifies column headers and their positions.
3. Extracts values from cells based on header-to-column mapping.
4. This would be more robust than regex for complex tables but requires more development time.

### Step 3: Validation and Deduplication

Add post-processing to:
1. Remove duplicate extractions (same property and value within 0.1% tolerance).
2. Log extraction statistics (how many values extracted per property).
3. Validate extracted values fall within expected ranges.

### Step 4: Testing and Iteration

1. Run the improved extraction on the same query.
2. Compare the number of chunks receiving `schema_boost` before and after.
3. Manually inspect a sample of chunks to verify correctness.
4. Iterate on patterns based on false positives/negatives.

## Expected Improvements

With the enhanced regex patterns, we expect:

1. **Increased extraction success rate**: From ~2-3 chunks (current) to 30-50+ chunks receiving `schema_boost` per query.
2. **Better coverage of table formats**: Capture data from dense tabular layouts, not just prose.
3. **Reduced false negatives**: Multi-pattern approach ensures we don't miss valid data due to formatting variations.
4. **Maintained precision**: Validation ranges prevent false positives from unrelated numbers.

## Success Metrics

After implementation, success will be measured by:

1. **Schema boost frequency**: >30% of top-100 chunks should receive `schema_boost` for quantitative queries.
2. **Data extraction yield**: Each boosted chunk should extract 2-5 data points on average.
3. **Refined answer quality**: Generated tables should contain 15-25 distinct data entries from diverse sources.
4. **No performance degradation**: Extraction should complete in <1 second for 100 chunks (regex is fast).

## Next Steps

1. Implement the multi-pattern extraction function in `query_local_rag.py`.
2. Test on existing queries to validate performance.
3. Compare refined answers before/after to quantify improvement.
4. Document any remaining edge cases for future iteration.

