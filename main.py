"""The 2 AM Fridge Excuse — one-line entry writer.

Writes the fridge's excuse to /output/entry.txt (the grader's gate:
UTF-8, 1-100 characters, at most 15 words).
"""

from pathlib import Path

ENTRY = "Sorry, the last cheese stick saw you coming at 2 AM and chose death."


def main() -> None:
    # Self-check against the published gate before writing anything:
    # one line, at most 15 words, 1-100 characters.
    assert "\n" not in ENTRY
    assert len(ENTRY.split()) <= 15
    assert 1 <= len(ENTRY) <= 100
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
