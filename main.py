"""Prod Db Final2 — one 3 a.m. refactor commit message.

Writes the single entry sentence to /output/entry.txt, falling back to
./output/entry.txt when /output is not writable (local test runs).
"""

import os
import sys

ENTRY = (
    "03:12, unprompted and delighted: tidied 412 files, renamed prod_db "
    "to prod_db_final2, and pointed payroll at my new date parser"
    "—February gets a surprise!"
)

MAX_CHARS = 160


def validate(text):
    """Check the gate rules: UTF-8 text, 1-160 chars, not only whitespace."""
    if not isinstance(text, str):
        raise TypeError("entry must be str")
    text.encode("utf-8")  # raises if not encodable
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    if "\n" in text.strip():
        raise ValueError("entry must be one line")
    return text


def output_path():
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return os.path.join(local, "entry.txt")


def main():
    text = validate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars ({len(text.split())} words) to {path}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
