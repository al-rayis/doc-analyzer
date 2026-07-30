"""
Doc Analyzer — Terminal dashboard renderer.

Draws a clean, structured report in the terminal
using box-drawing characters and aligned columns.
"""

import shutil
from datetime import datetime


# ── layout helpers ────────────────────────────────────────────

def _bar(value: int, max_value: int, width: int = 30) -> str:
    """Return a proportional █ bar string."""
    if max_value == 0:
        return ""
    filled = int((value / max_value) * width)
    return "█" * filled


def _section(title: str) -> str:
    """Return a section header line."""
    term_width = shutil.get_terminal_size().columns
    line = "─" * (term_width - 2)
    return f"\n  {title}\n  {line}"


def _pad_right(text: str, width: int) -> str:
    """Pad text to a fixed width for column alignment."""
    return text.ljust(width)


# ── public rendering ──────────────────────────────────────────

def render_header():
    """Print the Doc Analyzer title banner."""
    term_width = shutil.get_terminal_size().columns
    print()
    print("  " + "=" * (term_width - 4))
    print("  " + "  DOC ANALYZER  ".center(term_width - 4))
    print("  " + "  Document Intelligence Tool  ".center(term_width - 4))
    print("  " + "=" * (term_width - 4))
    print()


def render_file_info(info: dict):
    """Print file metadata section."""
    print(_section("FILE INFORMATION"))
    print(f"    Name       : {info['name']}")
    print(f"    Type       : {info['type'].upper()}")
    print(f"    Size       : {info['size_mb']} MB ({info['size_bytes']:,} bytes)")
    print(f"    Full path  : {info['path']}")
    if "pages" in info:
        print(f"    Pages      : {info['pages']}")


def render_stats(analysis: dict):
    """Print numerical statistics in a table."""
    print(_section("DOCUMENT STATISTICS"))

    stats = [
        ("Word count", f"{analysis['word_count']:,}"),
        ("Character count", f"{analysis['char_count']:,}"),
        ("Alpha characters", f"{analysis['alpha_char_count']:,}"),
        ("Unique words", f"{analysis['unique_words']:,}"),
        ("Sentences (est.)", f"{analysis['sentence_count']:,}"),
        ("Avg word length", f"{analysis['avg_word_length']} chars"),
        ("Lexical diversity", f"{analysis['lexical_diversity']}"),
        ("Reading time", f"{analysis['reading_time_min']} min"),
    ]

    for label, value in stats:
        print(f"    {_pad_right(label, 20)} {value}")


def render_char_frequency(top_chars: list[tuple[str, int]], max_items: int = 20):
    """Print horizontal bar chart of most frequent characters."""
    print(_section(f"TOP {max_items} CHARACTERS BY FREQUENCY"))

    if not top_chars:
        print("    (no alpha characters found)")
        return

    max_count = top_chars[0][1]

    for char, count in top_chars[:max_items]:
        bar = _bar(count, max_count, width=35)
        display = repr(char)[1:-1]  # strip quotes, show escape sequences plainly
        print(f"    {display:6s} │ {bar} {count:,}")


def render_footer():
    """Print report footer."""
    print(_section("END OF REPORT"))
    print(f"    Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()


def render_full(file_info: dict, analysis: dict, max_chars: int = 20):
    """Render the complete dashboard."""
    render_header()
    render_file_info(file_info)
    render_stats(analysis)
    render_char_frequency(analysis["top_characters"], max_items=max_chars)
    render_footer()
