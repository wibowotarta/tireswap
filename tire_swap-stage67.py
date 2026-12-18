# === Stage 67: Постраничная навигация ===
# Project: TireSwap
"""TireSwap pagination: page navigation that works with any input source.

This module provides a tiny, dependency-free pagination helper so that
list-based views (kits, swaps, storage records, appointments) can offer
"next"/"prev" behaviour without relying on the real terminal.

Identifiers, comments and strings are written in English.
"""

from __future__ import annotations

PAGE_SIZE = 5


def get_page_number(raw: str) -> int:
    """Turn arbitrary user input into a safe 1-based page number.

    Anything that is not a positive integer collapses to page 1, so the
    function never raises and never depends on the terminal being
    interactive.
    """
    cleaned = raw.strip()
    if not cleaned:
        return 1
    try:
        value = int(cleaned)
    except ValueError:
        return 1
    return value if value > 0 else 1


def page_bounds(page: int, total: int, page_size: int = PAGE_SIZE) -> tuple[int, int, int]:
    """Return (current_page, first_index, last_index) for a page.

    ``first_index`` and ``last_index`` are zero-based positions into the
    full collection. When the requested page is beyond the available data
    the function clamps to the final page instead of raising.
    """
    if total <= 0:
        return page, 0, 0
    total_pages = (total + page_size - 1) // page_size
    current = max(1, min(page, total_pages))
    first = (current - 1) * page_size
    last = min(first + page_size - 1, total - 1)
    return current, first, last


def has_next(page: int, total: int, page_size: int = PAGE_SIZE) -> bool:
    """True when another page follows the current one."""
    total_pages = (total + page_size - 1) // page_size
    return page < total_pages


def has_prev(page: int) -> bool:
    """True when a previous page exists."""
    return page > 1


def render_navigation(page: int, total: int, page_size: int = PAGE_SIZE) -> str:
    """Build a plain-text navigation hint usable in both terminals and tests."""
    total_pages = (total + page_size - 1) // page_size if total else 1
    current = max(1, min(page, total_pages))
    if total_pages <= 1:
        return "No pages to navigate."
    arrow = "->" if has_next(current) else "<"
    back = "<-" if has_prev(current) else ">"
    return f"Page {current}/{total_pages} {back} {arrow}"


def read_page_number(prompt: str = "Enter page number (blank for 1): ") -> int:
    """Ask the user for a page number, then return a validated integer.

    The prompt is a parameter so callers can reuse this for kits, swaps,
    storage and appointments without duplicating logic.
    """
    raw = input(prompt)
    return get_page_number(raw)
