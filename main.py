"""One Line of Earned Pride.

Writes a single line of text -- a quiet, earned moment of pride --
to $MAKEFUN_OUTPUT_DIR/entry.txt. Python standard library only.
Deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "She failed her driving test four times; on the fifth, she parked "
    "the car, turned off the engine, and sat there a moment longer "
    "than she needed to."
)


def main():
    # The gate requires 1-240 characters; refuse to write an invalid entry.
    if not 1 <= len(ENTRY) <= 240 or not ENTRY.strip():
        raise ValueError("entry must be 1-240 non-blank characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
