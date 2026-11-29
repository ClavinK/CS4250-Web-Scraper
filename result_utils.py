"""Search-result presentation helpers required by the project specification."""

from __future__ import annotations

import re
from math import ceil
from typing import Any

from text_processing import transform


def make_snippet(content: str, query: str, max_chars: int = 240) -> str:
    """Return a short content excerpt centered near the first query-term match."""
    if not isinstance(content, str) or not content.strip():
        return ""
    if max_chars < 1:
        return ""

    query_terms = set(transform(query))
    words = list(re.finditer(r"\S+", content))
    if not words:
        return ""

    start_index = 0
    for index, match in enumerate(words):
        if query_terms.intersection(transform(match.group())):
            start_index = index
            break

    start = max(0, words[start_index].start() - max_chars // 3)
    end = min(len(content), start + max_chars)
    snippet = content[start:end].strip()
    if start > 0:
        snippet = "..." + snippet
    if end < len(content):
        snippet += "..."
    return snippet


def paginate_results(results: list[dict[str, Any]], page: int = 1, page_size: int = 5) -> dict[str, Any]:
    """Return one page of results; the project default is five documents."""
    if page_size < 1:
        raise ValueError("page_size must be at least 1")
    total = len(results)
    total_pages = ceil(total / page_size) if total else 0
    page = max(1, page)
    start = (page - 1) * page_size
    return {
        "results": results[start : start + page_size],
        "page": page,
        "page_size": page_size,
        "total_results": total,
        "total_pages": total_pages,
        "has_previous": page > 1 and page <= total_pages,
        "has_next": page < total_pages,
    }
