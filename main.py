"""Adulthood, Reviewed in One Sentence.

Writes one single-line product review of being an adult to
/output/entry.txt: 24 words of plain text, no links, images or line
breaks, in the voice of a one-star store review.
"""

from pathlib import Path

ENTRY = "One star: I bought adulthood for the freedom and got a full-time job answering emails, paying bills, and Googling whether this pain is normal."

# The competition gate: 1-160 characters, at most 25 words, one line.
assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars"
assert len(ENTRY.split()) <= 25, f"entry is {len(ENTRY.split())} words"
assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
