# src/page_filter.py
"""Detect PDF pages that are dominated by figures/images."""
from __future__ import annotations

import pymupdf  # PyMuPDF


def image_coverage(page: pymupdf.Page) -> float:
    """Return the fraction of the page area covered by images (0.0–1.0).

    Counts the union of image rectangles on the page, clamped to the
    page rectangle, so overlapping images aren't double-counted.
    """
    page_rect = page.rect
    page_area = page_rect.width * page_rect.height
    if page_area <= 0:
        return 0.0

    covered = pymupdf.Rect()  # empty rect
    for img in page.get_images(full=True):
        xref = img[0]
        for rect in page.get_image_rects(xref):
            # Clamp to page bounds in case an image extends past the page
            clipped = rect & page_rect
            if clipped.is_valid and not clipped.is_empty:
                covered |= clipped  # union of rects

    return covered.get_area() / page_area


def is_figure_heavy(
    page: pymupdf.Page,
    threshold: float = 0.5,
) -> bool:
    """Return True if images cover >= ``threshold`` of the page area.

    Args:
        page: A PyMuPDF page.
        threshold: Fraction of page area (0.0–1.0) above which the page
            is considered figure-heavy. Default 0.5 (50%).

    Returns:
        True if the page is figure-heavy, False otherwise.
    """
    return image_coverage(page) >= threshold