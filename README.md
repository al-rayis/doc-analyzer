# Doc Analyzer

**Document Intelligence Tool** — analyze, convert, and understand your documents from the terminal.

I built this tool to automate document analysis for my research work in semantic interoperability, ontology engineering, and smart campus data. It started as a quick script to profile large text corpora and evolved into a reusable toolkit for any researcher who needs fast, structured insight into their documents without opening heavy software.

## Features

- **Full document statistics** — word count, character frequency, unique words, sentence count, reading time, lexical diversity
- **Character frequency bar charts** — visual breakdown of most-used letters
- **PDF to DOCX conversion** — extract text and save as formatted Word documents
- **Interactive CLI** — menu-driven interface, no memorizing commands
- **Works with any text file** — TXT, PDF, and easily extensible

## Quick Start

```bash
# Clone the repo
git clone https://github.com/al-rayis/doc-analyzer.git
cd doc-analyzer

# Install dependencies
pip install -r requirements.txt

# Run interactive mode
python3 main.py

# Or use direct commands
python3 main.py analyze document.pdf
python3 main.py convert document.pdf output.docx
```

## Usage

### Interactive Mode

```
python3 main.py
```

Choose from:
1. **Analyze document** — extract text and display full statistics dashboard
2. **Convert PDF to Word (DOCX)** — one-click PDF to editable DOCX
3. **Full analysis + convert** — analyze then optionally export
4. **Exit**

### Command-Line Mode

```bash
# Analyze any text or PDF file
python3 main.py analyze books/frankenstein.txt

# Convert PDF to Word
python3 main.py convert paper.pdf paper.docx
```

## Example Output

```
============================================================================
                                  DOC ANALYZER
                           Document Intelligence Tool
============================================================================

  FILE INFORMATION
  ────────────────────────────────────────────────────────────────
    Name       : frankenstein.txt
    Type       : TEXT
    Size       : 0.42 MB (438,155 bytes)

  DOCUMENT STATISTICS
  ────────────────────────────────────────────────────────────────
    Word count           75,767
    Character count      428,090
    Alpha characters     337,020
    Unique words         11,674
    Sentences (est.)     3,530
    Avg word length      4.6 chars
    Lexical diversity    0.154
    Reading time         378.8 min

  TOP 20 CHARACTERS BY FREQUENCY
  ────────────────────────────────────────────────────────────────
    e      │ ███████████████████████████████████ 44,538
    t      │ ███████████████████████ 29,493
    a      │ ████████████████████ 25,894
    ...
```

## Requirements

- Python 3.9+
- [PyMuPDF](https://pypi.org/project/PyMuPDF/) — PDF text extraction
- [python-docx](https://pypi.org/project/python-docx/) — DOCX generation

## Why I Built This

As a PhD researcher working with large corpora of academic papers, energy data reports, and ontology specifications, I needed a quick way to profile documents without launching heavy desktop tools. Doc Analyzer gives me instant word counts, character distributions, and readability metrics right in the terminal. It also handles PDF-to-DOCX conversion for when I need to extract text from publisher-formatted papers for analysis.

This is a small, focused tool — not a full document management system. It does one thing well: tell you what's inside your documents, fast.

## License

MIT. See [LICENSE](LICENSE).

## Author

[Abdelrhman Rayis](https://alrayis.com), PhD researcher in the School of Computing and Mathematics, Keele University.
