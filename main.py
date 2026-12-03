"""One-star Earth review, filed by a disappointed alien tourist.

Writes the two-sentence verdict to /output/entry.txt. Deterministic:
the same bytes on every run, well inside the 1-250 character gate.
"""

import os
import re

MAX_CHARS = 250
MAX_SENTENCES = 2

REVIEW = (
    "Nobody warned me Earth's star cooks exposed skin, so I hid under "
    "white paste while natives lay beneath it on purpose, calling the "
    "damage a tan. "
    "One star: the beach is an open-air oven with a view, and the "
    "locals are the meal."
)


def validate_gate(text: str) -> None:
    """Fail loudly if the verdict would breach the competition gate."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars; gate is 1-{MAX_CHARS}")
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    if not 1 <= len(sentences) <= MAX_SENTENCES:
        raise ValueError(
            f"entry has {len(sentences)} sentences; gate is at most {MAX_SENTENCES}"
        )
    if "\n" in text or text != text.strip():
        raise ValueError("entry must be a single trimmed line")


def main() -> None:
    validate_gate(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
