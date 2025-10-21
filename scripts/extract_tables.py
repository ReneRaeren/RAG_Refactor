#!/usr/bin/env python3
"""
Table Extraction Script for DoclingDocument JSON files

This script extracts structured table data from DoclingDocument JSON files
and generates corresponding table JSON files for RAG integration.

Usage:
    python extract_tables.py

Requirements:
    - docling (already in requirements.txt)
    - Standard Python libraries: json, os, re, pathlib

Author: RAG System Enhancement Project
Date: 2025-10-17
"""

import json
import os
import re
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Any


class TableExtractor:
    """Extracts tables from DoclingDocument JSON files."""

    def __init__(self, base_dir: str):
        """Initialize the extractor.

        Args:
            base_dir: Base directory containing docling_out folder
        """
        self.base_dir = Path(base_dir)
        self.docling_out_dir = self.base_dir / "data" / "docling_out"

    def extract_tables_from_document(self, json_file: Path, md_file: Path) -> Dict[str, Any]:
        """Extract all tables from a single document.

        Args:
            json_file: Path to the DoclingDocument JSON file
            md_file: Path to the corresponding markdown file

        Returns:
            Dictionary containing extracted table data
        """
        print(f"Processing: {json_file}")

        # Load JSON document
        with open(json_file, 'r', encoding='utf-8') as f:
            doc_data = json.load(f)

        # Load markdown for cross-validation
        md_content = self._load_markdown_file(md_file)

        # Extract document metadata
        paper_id = doc_data.get('name', json_file.stem)

        # Find all tables in the document
        tables = doc_data.get('tables', [])
        extracted_tables = []

        for i, table_data in enumerate(tables):
            table_info = self._extract_single_table(table_data, doc_data, md_content, paper_id, i)
            if table_info:
                extracted_tables.append(table_info)

        return {
            'paper_id': paper_id,
            'source_json': str(json_file),
            'source_md': str(md_file),
            'extraction_date': self._get_current_timestamp(),
            'total_tables_found': len(tables),
            'tables_extracted': len(extracted_tables),
            'tables': extracted_tables
        }

    def _extract_single_table(self, table_data: Dict, doc_data: Dict, md_content: str,
                            paper_id: str, table_index: int) -> Optional[Dict[str, Any]]:
        """Extract data for a single table.

        Args:
            table_data: Table data from JSON
            doc_data: Full document data
            md_content: Markdown content for validation
            paper_id: Document identifier
            table_index: Index of this table in the document

        Returns:
            Structured table data or None if extraction fails
        """
        try:
            # Generate table ID
            table_id = f"Table_{table_index + 1}"

            # Extract basic table information
            caption = self._extract_caption(table_data, doc_data)
            markdown_content = self._convert_table_to_markdown(table_data)

            # Cross-validate with markdown file
            md_validation = self._validate_with_markdown(markdown_content, md_content, table_id)

            # Extract context information
            context_info = self._extract_context_info(table_data, doc_data, paper_id, table_id)

            return {
                'table_id': table_id,
                'paper_id': paper_id,
                'source_path': str(doc_data.get('name', 'unknown')),
                'caption': caption,
                'content_markdown': markdown_content,
                'markdown_validation': md_validation,
                'context': context_info,
                'table_metadata': {
                    'bbox': table_data.get('prov', [{}])[0].get('bbox', {}),
                    'page_no': table_data.get('prov', [{}])[0].get('page_no', 0),
                    'label': table_data.get('label', ''),
                }
            }

        except Exception as e:
            print(f"Error extracting table {table_index + 1}: {str(e)}")
            return None

    def _convert_table_to_markdown(self, table_data: Dict) -> str:
        """Convert table cells to markdown format.

        Args:
            table_data: Table data from JSON

        Returns:
            Markdown representation of the table
        """
        cells = table_data.get('data', {}).get('table_cells', [])

        if not cells:
            return ""

        # Group cells by rows and columns
        rows = {}
        for cell in cells:
            row_idx = cell.get('start_row_offset_idx', 0)
            col_idx = cell.get('start_col_offset_idx', 0)

            if row_idx not in rows:
                rows[row_idx] = {}
            rows[row_idx][col_idx] = cell.get('text', '')

        # Convert to markdown
        markdown_lines = []
        for row_idx in sorted(rows.keys()):
            row_cells = []
            for col_idx in sorted(rows[row_idx].keys()):
                text = rows[row_idx][col_idx]
                # Escape pipes in cell content
                text = text.replace('|', '\\|')
                row_cells.append(text)

            markdown_lines.append('| ' + ' | '.join(row_cells) + ' |')

            # Add separator line after header
            if row_idx == 0:
                separator_cells = []
                for col_idx in sorted(rows[row_idx].keys()):
                    separator_cells.append('---')
                markdown_lines.append('| ' + ' | '.join(separator_cells) + ' |')

        return '\n'.join(markdown_lines)

    def _extract_caption(self, table_data: Dict, doc_data: Dict) -> str:
        """Extract table caption from document.

        Args:
            table_data: Table data from JSON
            doc_data: Full document data

        Returns:
            Caption text or empty string if not found
        """
        # Look for captions in the table data
        captions = table_data.get('captions', [])
        if captions:
            # Get caption text from the first caption
            caption_ref = captions[0].get('$ref', '')
            if caption_ref:
                # Extract caption from texts section
                caption_id = caption_ref.split('/')[-1]
                texts = doc_data.get('texts', [])
                for text_item in texts:
                    if text_item.get('self_ref', '').endswith(f"/{caption_id}"):
                        return text_item.get('text', '')

        return ""

    def _validate_with_markdown(self, table_markdown: str, md_content: str, table_id: str) -> Dict[str, Any]:
        """Validate extracted table against markdown file.

        Args:
            table_markdown: Extracted table in markdown format
            md_content: Full markdown content
            table_id: Table identifier

        Returns:
            Validation results
        """
        validation = {
            'found_in_markdown': False,
            'content_matches': False,
            'line_numbers': [],
            'similarity_score': 0.0
        }

        # Find table in markdown content
        lines = md_content.split('\n')
        table_start = -1
        table_end = -1

        for i, line in enumerate(lines):
            if line.strip().startswith('|') and not line.strip().startswith('| ---'):
                if table_start == -1:
                    table_start = i
                table_end = i + 1
            elif table_start != -1 and not line.strip().startswith('|'):
                break

        if table_start != -1:
            validation['found_in_markdown'] = True
            validation['line_numbers'] = [table_start, table_end]

            # Extract markdown table content for comparison
            md_table_content = '\n'.join(lines[table_start:table_end])

            # Simple similarity check (can be enhanced)
            extracted_lines = table_markdown.strip().split('\n')
            md_lines = md_table_content.strip().split('\n')

            if len(extracted_lines) > 0 and len(md_lines) > 0:
                # Basic structure comparison
                validation['content_matches'] = len(extracted_lines) >= len(md_lines) * 0.8

        return validation

    def _extract_context_info(self, table_data: Dict, doc_data: Dict, paper_id: str, table_id: str) -> Dict[str, Any]:
        """Extract context information for the table.

        Args:
            table_data: Table data from JSON
            doc_data: Full document data
            paper_id: Document identifier
            table_id: Table identifier

        Returns:
            Context information dictionary
        """
        context = {
            'references_in_text': [],
            'surrounding_context': [],
            'page_number': table_data.get('prov', [{}])[0].get('page_no', 0)
        }

        # Find text references to this table
        all_texts = doc_data.get('texts', [])

        for text_item in all_texts:
            text_content = text_item.get('text', '')
            if table_id.lower() in text_content.lower() or f"table {table_id.split('_')[1]}" in text_content.lower():
                context['references_in_text'].append({
                    'content': text_content,
                    'page_no': text_item.get('prov', [{}])[0].get('page_no', 0)
                })

        # Extract surrounding context (this is simplified - could be enhanced)
        context['surrounding_context'] = self._get_surrounding_context(table_data, doc_data)

        return context

    def _get_surrounding_context(self, table_data: Dict, doc_data: Dict) -> List[str]:
        """Get surrounding text context for the table.

        Args:
            table_data: Table data from JSON
            doc_data: Full document data

        Returns:
            List of surrounding text paragraphs
        """
        # This is a simplified implementation
        # In a full implementation, you might want to find text blocks
        # that appear immediately before/after the table in the document structure

        surrounding = []

        # Look for text blocks that mention tables or contain relevant context
        all_texts = doc_data.get('texts', [])
        table_mention_pattern = re.compile(r'table\s+\d+', re.IGNORECASE)

        for text_item in all_texts:
            text_content = text_item.get('text', '')
            if table_mention_pattern.search(text_content) and len(text_content.strip()) > 50:
                surrounding.append(text_content.strip())

        return surrounding[:3]  # Return up to 3 context paragraphs

    def _load_markdown_file(self, md_file: Path) -> str:
        """Load markdown file content.

        Args:
            md_file: Path to markdown file

        Returns:
            File content as string
        """
        try:
            with open(md_file, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            print(f"Warning: Could not load markdown file {md_file}: {str(e)}")
            return ""

    def _get_current_timestamp(self) -> str:
        """Get current timestamp.

        Returns:
            Current timestamp in ISO format
        """
        from datetime import datetime
        return datetime.now().isoformat()

    def process_all_documents(self) -> Dict[str, Any]:
        """Process all documents in the docling_out directory.

        Returns:
            Summary of processing results
        """
        results = {
            'total_documents': 0,
            'successful_extractions': 0,
            'failed_extractions': 0,
            'total_tables_found': 0,
            'total_tables_extracted': 0,
            'errors': []
        }

        # Find all JSON files (including *main.json and other json files like gollakota2018.json)
        json_files = []
        for json_file in self.docling_out_dir.rglob("*.json"):
            # Skip files that are already table output files or metadata files
            if not json_file.name.endswith('_tables.json') and not json_file.name.endswith('_metadata.json'):
                json_files.append(json_file)

        for json_file in json_files:
            results['total_documents'] += 1

            # Find corresponding markdown file
            # Handle both *main.json -> *main.md and *.json -> *.md patterns
            if json_file.name.endswith('_main.json'):
                md_file = json_file.with_suffix('.md')
            else:
                # For files like gollakota2018.json, look for gollakota2018.md
                md_file = json_file.with_suffix('.md')

            try:
                # Extract tables from this document
                doc_result = self.extract_tables_from_document(json_file, md_file)

                # Save results to file
                output_file = json_file.parent / f"{json_file.stem}_tables.json"
                with open(output_file, 'w', encoding='utf-8') as f:
                    json.dump(doc_result, f, indent=2, ensure_ascii=False)

                results['successful_extractions'] += 1
                results['total_tables_found'] += doc_result['total_tables_found']
                results['total_tables_extracted'] += doc_result['tables_extracted']

                print(f"✓ Extracted {doc_result['tables_extracted']} tables from {json_file.name}")

            except Exception as e:
                results['failed_extractions'] += 1
                error_msg = f"Failed to process {json_file}: {str(e)}"
                results['errors'].append(error_msg)
                print(f"✗ {error_msg}")

        return results


def main():
    """Main execution function."""
    print("Starting table extraction from DoclingDocument files...")
    print("=" * 60)

    # Initialize extractor
    base_dir = "/Users/renebuttgen/Paper_review_V3/RAG_DOCLING_LIGHTRAG"
    extractor = TableExtractor(base_dir)

    # Process all documents
    results = extractor.process_all_documents()

    # Print summary
    print("\n" + "=" * 60)
    print("EXTRACTION SUMMARY")
    print("=" * 60)
    print(f"Total documents processed: {results['total_documents']}")
    print(f"Successful extractions: {results['successful_extractions']}")
    print(f"Failed extractions: {results['failed_extractions']}")
    print(f"Total tables found: {results['total_tables_found']}")
    print(f"Total tables extracted: {results['total_tables_extracted']}")

    if results['errors']:
        print(f"\nErrors encountered ({len(results['errors'])}):")
        for error in results['errors'][:5]:  # Show first 5 errors
            print(f"  - {error}")
        if len(results['errors']) > 5:
            print(f"  ... and {len(results['errors']) - 5} more errors")

    print("\nTable extraction completed!")
    print("Generated *_tables.json files are ready for manual review.")


if __name__ == "__main__":
    main()
