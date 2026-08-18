#!/usr/bin/env python3
"""Assemble a 50,000-character Chinese essay from chapter files."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CHAPTERS = ROOT / "chapters"
OUTPUT = ROOT / "五万字作文.md"


def main() -> None:
    files = sorted(CHAPTERS.glob("*.md"))
    if not files:
        raise SystemExit("no chapters found")
    parts = [p.read_text(encoding="utf-8").strip() for p in files]
    body = "\n\n".join(parts)
    hanzi = len(re.findall(r"[\u4e00-\u9fff]", body))
    colophon = f"\n\n---\n\n（全文汉字 {hanzi} 个，含标点与空白共计 {len(body)} 字。）\n"
    text = body + colophon
    OUTPUT.write_text(text, encoding="utf-8")
    print(f"wrote {OUTPUT.name}: {hanzi} hanzi, {len(text)} total characters")


if __name__ == "__main__":
    main()


if __name__ == "__main__":
    main()
