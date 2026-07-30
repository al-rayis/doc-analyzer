"""
Doc Analyzer — Document analysis and conversion toolkit.

Analyze text documents (TXT, PDF) for word counts, character
frequency, readability metrics, and convert PDFs to DOCX.

Usage:
    python3 main.py                          # interactive mode
    python3 main.py analyze <file>           # analyze only
    python3 main.py convert <pdf> [output]   # convert PDF to DOCX
"""

from doc_analyzer.analyzer import full_analysis, count_words, top_characters
from doc_analyzer.converter import extract_text, pdf_to_docx, get_file_info
from doc_analyzer.dashboard import render_full

__version__ = "1.0.0"
__all__ = [
    "full_analysis", "count_words", "top_characters",
    "extract_text", "pdf_to_docx", "get_file_info",
    "render_full",
]
