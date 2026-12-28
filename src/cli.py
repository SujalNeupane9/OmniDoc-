# src/cli.py
import argparse
from pathlib import Path

from src.config import INPUT_DIR, OUTPUT_DIR
from src.converter import pdf_to_markdown


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="omnidoc",
        description="Convert PDF files to Markdown using LFM3-Omni-2B.",
    )
    parser.add_argument(
        "input",
        type=Path,
        help=f"PDF file (or a folder under {INPUT_DIR})",
    )
    parser.add_argument(
        "-o", "--output",
        type=Path,
        default=None,
        help=f"Output .md path (default: {OUTPUT_DIR}/<name>.md)",
    )
    args = parser.parse_args()

    in_path: Path = args.input
    if not in_path.exists():
        parser.error(f"Input not found: {in_path}")

    out_path: Path = args.output
    if out_path is None:
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        out_path = OUTPUT_DIR / (in_path.stem + ".md")
    else:
        out_path.parent.mkdir(parents=True, exist_ok=True)

    print(f"Converting {in_path} → {out_path}")
    md = pdf_to_markdown(in_path)
    out_path.write_text(md, encoding="utf-8")
    print(f"Done. Wrote {len(md):,} chars to {out_path}")


if __name__ == "__main__":
    main()