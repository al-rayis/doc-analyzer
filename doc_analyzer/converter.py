"""
Doc Analyzer — Document converter.

Handles PDF text extraction and PDF-to-DOCX conversion.
"""

import os
from pathlib import Path


def get_file_info(path: str) -> dict:
    """Return file metadata: name, size, type, page count."""
    p = Path(path)
    info = {
        "name": p.name,
        "path": str(p.resolve()),
        "size_bytes": p.stat().st_size,
        "size_mb": round(p.stat().st_size / (1024 * 1024), 2),
        "extension": p.suffix.lower(),
        "type": _file_type(p.suffix.lower()),
    }

    if info["type"] == "pdf":
        try:
            import pymupdf
            doc = pymupdf.open(path)
            info["pages"] = len(doc)
            doc.close()
        except Exception:
            info["pages"] = "unknown"

    return info


def extract_text(path: str) -> str:
    """Extract full text from a PDF or TXT file."""
    ext = Path(path).suffix.lower()

    if ext == ".txt":
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            return f.read()

    if ext == ".pdf":
        import pymupdf
        doc = pymupdf.open(path)
        text = ""
        for page in doc:
            text += page.get_text()
        doc.close()
        return text

    raise ValueError(f"Unsupported file type: {ext}")


def pdf_to_docx(pdf_path: str, output_path: str = None) -> str:
    """Convert a PDF file to a DOCX file.

    If output_path is not provided, creates one alongside the PDF
    with the same name and .docx extension.
    Returns the path to the created DOCX file.
    """
    from docx import Document

    text = extract_text(pdf_path)
    doc = Document()

    # Add title
    doc.add_heading(Path(pdf_path).stem, level=0)

    # Split text into paragraphs and add them
    paragraphs = text.split("\n")
    for para in paragraphs:
        stripped = para.strip()
        if stripped:
            doc.add_paragraph(stripped)

    if output_path is None:
        output_path = str(Path(pdf_path).with_suffix(".docx"))

    doc.save(output_path)
    return output_path


def _file_type(ext: str) -> str:
    """Map extension to user-friendly type label."""
    mapping = {
        ".pdf": "pdf",
        ".txt": "text",
        ".md": "markdown",
        ".docx": "word",
        ".doc": "word",
    }
    return mapping.get(ext, "unknown")
