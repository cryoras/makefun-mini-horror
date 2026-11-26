#!/usr/bin/env python3
"""Two-Sentence Horror — make.fun entry (program/v1).

Writes one original two-sentence horror story to /output/entry.txt.

The story: an archivist cataloguing missing-persons files finds a folder
full of his own handwriting, and its last page is a photograph of himself,
taken yesterday, filing it. The second sentence re-reads the first: he has
been documenting his own disappearance all along, and the horror is never
named — the reader is left to fill in what took him.
"""

import os

# The entry: exactly two sentences, 164 characters, well inside the
# 1–400 character gate. No gore, no named monster — the dread is implied.
STORY = (
    "I catalogue missing-persons files, and one folder has my handwriting "
    "on every page except the last. "
    "The last page is a photograph of me, taken yesterday, filing it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate requires 1–400 characters of non-blank UTF-8 text; fail
    # loudly here rather than shipping an entry the judge never sees.
    text = STORY.strip()
    if not text or len(text) > 400:
        raise SystemExit("story violates the 1-400 character gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # A one-line confirmation on stdout; the entry itself stays byte-exact.
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
