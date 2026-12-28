# src/pdf_render.py
from pathlib import Path
import pymupdf   # PyMuPDF

from src.config import PDF_DPI


def render_pdf_pages(pdf_path: str | Path, dpi: int = PDF_DPI) -> list[bytes]:
    """Render each page of a PDF to PNG bytes, in order."""
    doc = pymupdf.open(pdf_path)
    pages: list[bytes] = []
    for page in doc:
        pix = page.get_pixmap(dpi=dpi)
        pages.append(pix.tobytes("png"))
    doc.close()
    return pages