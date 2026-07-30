"""
Doc Analyzer — Core text analysis engine.

Handles word counting, character frequency analysis,
readability metrics, and document statistics.
"""

import re
from collections import Counter


def count_words(text: str) -> int:
    """Return total word count."""
    words = text.split()
    return len(words)


def count_characters(text: str) -> dict[str, int]:
    """Return character frequency dict (lowercased)."""
    text = text.lower()
    return dict(Counter(text))


def top_characters(char_dict: dict[str, int], n: int = 26) -> list[tuple[str, int]]:
    """Return top N characters sorted by frequency descending."""
    sorted_items = sorted(char_dict.items(), key=lambda x: x[1], reverse=True)
    return sorted_items[:n]


def unique_words(text: str) -> int:
    """Return count of unique words (case-insensitive)."""
    words = text.lower().split()
    return len(set(words))


def reading_time(word_count: int, wpm: int = 200) -> float:
    """Estimate reading time in minutes."""
    return round(word_count / wpm, 1)


def avg_word_length(text: str) -> float:
    """Return average word length in characters."""
    words = text.split()
    if not words:
        return 0.0
    total = sum(len(w) for w in words)
    return round(total / len(words), 1)


def sentence_count(text: str) -> int:
    """Estimate sentence count by splitting on sentence-ending punctuation."""
    sentences = re.split(r'[.!?]+', text)
    return len([s for s in sentences if s.strip()])


def lexical_diversity(text: str) -> float:
    """Return type-token ratio (unique words / total words)."""
    words = text.lower().split()
    if not words:
        return 0.0
    return round(len(set(words)) / len(words), 3)


def full_analysis(text: str) -> dict:
    """Run all metrics and return a structured dict."""
    wc = count_words(text)
    chars = count_characters(text)
    alpha_only = {c: n for c, n in chars.items() if c.isalpha()}
    top_chars = top_characters(alpha_only, n=20)

    return {
        "word_count": wc,
        "char_count": len(text),
        "unique_words": unique_words(text),
        "sentence_count": sentence_count(text),
        "reading_time_min": reading_time(wc),
        "avg_word_length": avg_word_length(text),
        "lexical_diversity": lexical_diversity(text),
        "alpha_char_count": sum(alpha_only.values()),
        "top_characters": top_chars,
    }
