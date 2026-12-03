"""One-star Earth review, filed by a disappointed alien tourist.

Writes the two-sentence verdict to /output/entry.txt. Deterministic:
the same bytes on every run, well inside the 1-250 character gate.
"""

import os

REVIEW = (
    "The brochure never mentioned that Earth's star cooks exposed skin; "
    "I spent the trip smeared in white paste while natives lay under it "
    "deliberately, calling the damage a tan. "
    "One star: the beach is a slow-cooking facility with a view."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
