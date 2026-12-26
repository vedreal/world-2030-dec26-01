"""Funniest One-Line World Prediction for 2030.

Writes the single entry line to /output/entry.txt, as the kit requires.
"""

import os
from pathlib import Path

ENTRY = (
    "In 2030, we'll skip meetings and send our AI summaries instead, "
    "then get blamed for decisions made by software politely apologizing to software."
)


def main() -> None:
    # Gate guard: the sealed scorer accepts only 1-180 UTF-8 characters.
    assert 1 <= len(ENTRY) <= 180 and ENTRY.strip() and "\n" not in ENTRY
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
