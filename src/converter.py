# src/converter.py
from pathlib import Path

import pymupdf  # PyMuPDF
from tqdm import tqdm

from src.config import PDF_DPI
from src.client import chat_image
from src.page_filter import is_figure_heavy


def pdf_to_markdown(pdf_path: str | Path) -> str:
    """Convert a PDF file to a single Markdown string (one call per page).

    Pages dominated by images are skipped to avoid hallucinated output.
    """
    doc = pymupdf.open(pdf_path)
    parts: list[str] = []

    for i, page in enumerate(tqdm(doc, desc="Converting pages"), start=1):
        if is_figure_heavy(page):
            parts.append(f"<!-- page {i}: figure-heavy, skipped -->")
            continue

        png = page.get_pixmap(dpi=PDF_DPI).tobytes("png")
        md = chat_image(png).strip()
        parts.append(f"<!-- page {i} -->\n\n{md}")

    doc.close()
    return "\n\n---\n\n".join(parts)