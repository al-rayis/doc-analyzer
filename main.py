#!/usr/bin/env python3
"""
Doc Analyzer — Interactive Document Intelligence Tool.

Analyze text documents and PDFs for word counts, character
frequency, readability, and more. Converts PDF to DOCX.

Usage:
    python3 main.py                          Interactive mode
    python3 main.py analyze <file>           Quick analysis
    python3 main.py convert <pdf> [output]   PDF to DOCX
"""

import sys
from pathlib import Path

from doc_analyzer.analyzer import full_analysis
from doc_analyzer.converter import extract_text, pdf_to_docx, get_file_info
from doc_analyzer.dashboard import render_full


def clear_screen():
    """Clear the terminal."""
    print("\033[2J\033[H", end="")


def press_enter():
    """Wait for user to press Enter."""
    input("\n  Press Enter to continue...")


def menu_analyze():
    """Interactive analysis flow."""
    clear_screen()
    print("\n  ╔══════════════════════════════════════════╗")
    print("  ║         ANALYZE DOCUMENT                 ║")
    print("  ╚══════════════════════════════════════════╝\n")
    print("  Supported formats: PDF, TXT\n")

    path = input("  Enter file path: ").strip()

    if not path:
        print("\n  [✗] No path entered.")
        press_enter()
        return

    if not Path(path).exists():
        print(f"\n  [✗] File not found: {path}")
        press_enter()
        return

    print("\n  [✓] Extracting text...")
    try:
        text = extract_text(path)
    except ValueError as e:
        print(f"\n  [✗] {e}")
        press_enter()
        return
    except Exception as e:
        print(f"\n  [✗] Failed to read file: {e}")
        press_enter()
        return

    print("  [✓] Running analysis...")
    info = get_file_info(path)
    analysis = full_analysis(text)

    clear_screen()
    render_full(info, analysis)
    press_enter()


def menu_convert():
    """Interactive PDF-to-DOCX conversion flow."""
    clear_screen()
    print("\n  ╔══════════════════════════════════════════╗")
    print("  ║       CONVERT PDF TO WORD (DOCX)         ║")
    print("  ╚══════════════════════════════════════════╝\n")

    path = input("  Enter PDF file path: ").strip()

    if not path:
        print("\n  [✗] No path entered.")
        press_enter()
        return

    if not Path(path).exists():
        print(f"\n  [✗] File not found: {path}")
        press_enter()
        return

    if Path(path).suffix.lower() != ".pdf":
        print("\n  [✗] Only PDF files can be converted to DOCX.")
        press_enter()
        return

    default_out = str(Path(path).with_suffix(".docx"))
    out = input(f"  Output path [{default_out}]: ").strip()
    output_path = out if out else default_out

    print("\n  [✓] Converting...")
    try:
        result = pdf_to_docx(path, output_path)
        print(f"\n  [✓] Conversion complete!")
        print(f"  [✓] Saved to: {result}")
    except Exception as e:
        print(f"\n  [✗] Conversion failed: {e}")

    press_enter()


def menu_full():
    """Analyze + convert in one flow."""
    clear_screen()
    print("\n  ╔══════════════════════════════════════════╗")
    print("  ║       FULL ANALYSIS + CONVERT            ║")
    print("  ╚══════════════════════════════════════════╝\n")
    print("  Supported formats: PDF, TXT\n")

    path = input("  Enter file path: ").strip()

    if not path:
        print("\n  [✗] No path entered.")
        press_enter()
        return

    if not Path(path).exists():
        print(f"\n  [✗] File not found: {path}")
        press_enter()
        return

    print("\n  [✓] Extracting text...")
    try:
        text = extract_text(path)
    except Exception as e:
        print(f"\n  [✗] Failed to read file: {e}")
        press_enter()
        return

    print("  [✓] Running analysis...")
    info = get_file_info(path)
    analysis = full_analysis(text)

    clear_screen()
    render_full(info, analysis)

    # Offer PDF conversion if applicable
    if info["type"] == "pdf":
        convert = input("\n  Convert this PDF to DOCX? (y/n): ").strip().lower()
        if convert == "y":
            default_out = str(Path(path).with_suffix(".docx"))
            out = input(f"  Output path [{default_out}]: ").strip()
            output_path = out if out else default_out
            print("\n  [✓] Converting...")
            try:
                result = pdf_to_docx(path, output_path)
                print(f"  [✓] Saved to: {result}")
            except Exception as e:
                print(f"  [✗] Conversion failed: {e}")

    press_enter()


def show_menu():
    """Display the main menu."""
    clear_screen()
    print()
    print("  ╔══════════════════════════════════════════════╗")
    print("  ║              DOC ANALYZER v1.0               ║")
    print("  ║        Document Intelligence Tool            ║")
    print("  ╠══════════════════════════════════════════════╣")
    print("  ║                                              ║")
    print("  ║  [1]  Analyze document                       ║")
    print("  ║  [2]  Convert PDF to Word (DOCX)             ║")
    print("  ║  [3]  Full analysis + convert                ║")
    print("  ║  [4]  Exit                                   ║")
    print("  ║                                              ║")
    print("  ╚══════════════════════════════════════════════╝")
    print()


def quick_analyze(path: str):
    """Non-interactive analysis (for CLI args)."""
    if not Path(path).exists():
        print(f"Error: file not found: {path}")
        sys.exit(1)

    text = extract_text(path)
    info = get_file_info(path)
    analysis = full_analysis(text)
    render_full(info, analysis)


def quick_convert(pdf_path: str, output_path: str = None):
    """Non-interactive conversion (for CLI args)."""
    if not Path(pdf_path).exists():
        print(f"Error: file not found: {pdf_path}")
        sys.exit(1)

    result = pdf_to_docx(pdf_path, output_path)
    print(f"Converted: {pdf_path} → {result}")


def interactive_loop():
    """Run the interactive menu loop."""
    while True:
        show_menu()
        choice = input("  Select an option [1-4]: ").strip()

        if choice == "1":
            menu_analyze()
        elif choice == "2":
            menu_convert()
        elif choice == "3":
            menu_full()
        elif choice == "4":
            clear_screen()
            print("\n  Goodbye!\n")
            break
        else:
            print("\n  [✗] Invalid choice. Press Enter to try again.")
            press_enter()


def main():
    """Entry point — dispatch based on CLI args or run interactive."""
    if len(sys.argv) > 1:
        cmd = sys.argv[1].lower()

        if cmd == "analyze" and len(sys.argv) >= 3:
            quick_analyze(sys.argv[2])

        elif cmd == "convert" and len(sys.argv) >= 3:
            out = sys.argv[3] if len(sys.argv) >= 4 else None
            quick_convert(sys.argv[2], out)

        elif cmd in ("-h", "--help", "help"):
            print(__doc__)

        else:
            print(f"Unknown command: {cmd}")
            print("Usage: python3 main.py [analyze|convert] <file>")
            sys.exit(1)
    else:
        interactive_loop()


if __name__ == "__main__":
    main()
