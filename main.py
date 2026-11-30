#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy — entry program (program/v1).

Writes the tournament-champion one-line hotel review, in a cat's voice,
to /output/entry.txt. Self-contained: the text is embedded below, no
network, no secrets, no files read from outside this repository.
"""

import os

ENTRY = (
    "Rated the staff one star for moving mid-nap; "
    "rated the bed five stars for being the staff. "
    "Management offered treats and I accepted the bribe."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Gate check: 1-159 UTF-8 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 159, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry is only whitespace"


if __name__ == "__main__":
    main()
