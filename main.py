#!/usr/bin/env python3
"""Hot Take entry.

Writes one line to /output/entry.txt: a single unhedged sentence
stating a controversial but true take on AI coding agents.
Standard library only, no network, deterministic output.
"""

from pathlib import Path

ENTRY = (
    "AI coding agents invent package names so confidently that your "
    "first honest reviewer is a failed install."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be 1 to 199 characters")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be one sentence")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
