"""Shared text transformation pipeline for documents and queries.

The same transformation must be used when building the inverted index and when
processing a user's query; otherwise equivalent terms may not match.
"""

from __future__ import annotations

import re
import unicodedata
from collections.abc import Iterable

try:
    from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS
except ImportError:  # Keeps the module usable before optional dependencies install.
    ENGLISH_STOP_WORDS = frozenset(
        "a an and are as at be by for from has he in is it of on or that the this to was were will with".split()
    )


TOKEN_PATTERN = re.compile(r"[a-z]+(?:'[a-z]+)?|\d+(?:\.\d+)?")


def tokenize(text: str) -> list[str]:
    """Return lowercase word/number tokens while discarding markup and symbols."""
    if not isinstance(text, str):
        return []
    normalized = unicodedata.normalize("NFKC", text).lower()
    return TOKEN_PATTERN.findall(normalized)


def normalize(tokens: Iterable[str]) -> list[str]:
    """Apply surface normalization to already-tokenized terms."""
    result = []
    for token in tokens:
        token = token.strip("'")
        if token and any(character.isalnum() for character in token):
            result.append(token)
    return result


def remove_stop_words(tokens: Iterable[str]) -> list[str]:
    """Remove common English function words."""
    return [token for token in tokens if token not in ENGLISH_STOP_WORDS]


def stem(token: str) -> str:
    """Apply a small Porter-style suffix stemmer without adding a runtime dependency.

    This intentionally handles common academic terms (e.g., studies -> studi,
    analyzing -> analyz, biological -> biolog) and is deterministic for both
    indexed documents and queries.
    """
    if len(token) <= 3:
        return token
    for suffix in ("ement", "ment", "ness", "ingly", "edly", "ing", "ers", "ies", "ed", "es", "s"):
        if token.endswith(suffix) and len(token) - len(suffix) >= 3:
            token = token[: -len(suffix)]
            if suffix == "ies":
                token += "i"
            break
    if token.endswith("ational"):
        token = token[:-5] + "e"
    elif token.endswith("tional"):
        token = token[:-2]
    elif token.endswith("izer"):
        token = token[:-1]
    elif token.endswith("ically"):
        token = token[:-4]
    elif token.endswith("ology") and len(token) > 6:
        token = token[:-1]
    elif token.endswith("able") and len(token) > 5:
        token = token[:-4]
    return token


def transform(text: str, *, stem_terms: bool = True) -> list[str]:
    """Run tokenization, normalization, stop-word removal, and stemming."""
    tokens = remove_stop_words(normalize(tokenize(text)))
    return [stem(token) for token in tokens] if stem_terms else tokens


def preprocess(text: str) -> list[str]:
    """Compatibility name used by the BM25 ranker."""
    return transform(text)
