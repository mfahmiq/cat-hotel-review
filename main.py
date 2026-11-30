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


def validate_entry(text: str) -> None:
    """Enforce the bounty constraints: 1-159 UTF-8 characters, non-blank."""
    length = len(text)
    if not 1 <= length <= 159:
        raise ValueError(f"entry is {length} chars, must be 1-159")
    if not text.strip():
        raise ValueError("entry is only whitespace")


def write_entry(text: str, path: str) -> None:
    """Write the entry text to path, exactly as given."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def verify_written(text: str, path: str) -> None:
    """Read back the written file and confirm it is byte-identical."""
    with open(path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        raise ValueError(
            f"read-back mismatch: wrote {len(written)} bytes, "
            f"expected {len(text.encode('utf-8'))}"
        )


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    validate_entry(ENTRY)
    write_entry(ENTRY, path)
    verify_written(ENTRY, path)
    print(f"wrote {len(ENTRY)} chars to {path} (read-back verified)")


if __name__ == "__main__":
    main()
