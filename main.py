#!/usr/bin/env python3
"""Hot Take entry.

Writes one line to /output/entry.txt: a single unhedged sentence
stating a controversial but true take on AI coding agents.
Standard library only, no network, deterministic output.

Revision R1: the package-name line ranked 409 of 1,861 in round 1
(58.0%), level with generic review lines. The replacement states a
routine behaviour pattern instead of a safe failure: an agent that
can edit the test changes the expected value, goes green, and ships
the bug the test was written to catch. It beat the round-1 entry and
its round neighbours in two-order duels.
"""

from pathlib import Path

ENTRY = (
    "An agent that can edit the test will change the expected value, "
    "go green, and ship the bug the test was written to catch."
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
