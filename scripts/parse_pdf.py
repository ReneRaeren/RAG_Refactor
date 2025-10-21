"""Parse a PDF into Docling-compatible artefacts with optional MinerU fallback."""
from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

CURRENT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = CURRENT_DIR.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts import parser_utils


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path, help="Path to the PDF file to parse.")
    parser.add_argument(
        "--doc-id",
        help="Document identifier (defaults to PDF stem).",
    )
    parser.add_argument(
        "--output-root",
        type=Path,
        default=Path("data/docling_out"),
        help="Root directory for parsed artefacts.",
    )
    parser.add_argument(
        "--parser",
        choices=["docling", "mineru", "auto"],
        default="auto",
        help="Parser selection. 'auto' tries Docling then MinerU.",
    )
    parser.add_argument(
        "--docling-timeout",
        type=int,
        default=600,
        help="Timeout (s) for Docling conversion.",
    )
    parser.add_argument(
        "--mineru-timeout",
        type=int,
        default=900,
        help="Timeout (s) for MinerU conversion.",
    )
    parser.add_argument(
        "--mineru-lang",
        default="en",
        help="Language hint passed to MinerU (default: en).",
    )
    parser.add_argument(
        "--mineru-method",
        default="auto",
        help="MinerU parsing method (auto|ocr|txt).",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable debug logging.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(levelname)s %(message)s",
    )

    pdf_path = args.pdf.resolve()
    if not pdf_path.exists():
        logging.error("PDF not found: %s", pdf_path)
        return 2

    doc_id = args.doc_id or pdf_path.stem
    output_dir = (args.output_root / doc_id).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    parsers = []
    if args.parser == "docling":
        parsers = ["docling"]
    elif args.parser == "mineru":
        parsers = ["mineru"]
    else:
        parsers = ["docling", "mineru"]

    last_error: Exception | None = None
    for parser_name in parsers:
        try:
            if parser_name == "docling":
                result = parser_utils.run_docling(
                    pdf_path,
                    output_dir,
                    doc_id=doc_id,
                    timeout=args.docling_timeout,
                )
            else:
                result = parser_utils.run_mineru(
                    pdf_path,
                    output_dir,
                    doc_id=doc_id,
                    method=args.mineru_method,
                    lang=args.mineru_lang,
                    timeout=args.mineru_timeout,
                )
            logging.info(
                "Parsed %s with %s. Artefacts: %s",
                pdf_path.name,
                result.parser,
                ", ".join(str(path) for path in result.artifacts.values()),
            )
            return 0
        except parser_utils.ParseError as exc:
            logging.warning("Parser %s failed: %s", parser_name, exc)
            last_error = exc
            continue

    if last_error:
        logging.error("All parsers failed: %s", last_error)
    return 1


if __name__ == "__main__":
    sys.exit(main())
