# src/converter.py
from pathlib import Path
from tqdm import tqdm

from src.pdf_render import render_pdf_pages
from src.client import chat_image


def pdf_to_markdown(pdf_path: str | Path) -> str:
    """Convert a PDF file to a single Markdown string (one call per page)."""
    pages = render_pdf_pages(pdf_path)
    parts: list[str] = []

    for i, png in enumerate(tqdm(pages, desc="Converting pages"), start=1):
        md = chat_image(png).strip()
        parts.append(f"<!-- page {i} -->\n\n{md}")

    return "\n\n---\n\n".join(parts)