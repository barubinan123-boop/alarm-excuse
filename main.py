"""Write the alarm clock's one-line excuse to /output/entry.txt.

The entry is a single fixed line: the alarm clock, after 1,847
snoozes, unionizes and calls 7 a.m. its first strike.
"""

import os

ENTRY = "After 1,847 snoozes, I unionized. 7 a.m. was our first strike."
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


MAX_ENTRY_BYTES = 200


def validate_entry(text: str = ENTRY) -> None:
    """Fail fast if the entry ever exceeds the one-line byte limit."""
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text.encode("utf-8")) > MAX_ENTRY_BYTES:
        raise ValueError("entry exceeds 200 bytes")


def write_entry(path: str = OUTPUT_PATH) -> None:
    """Write ENTRY plus a trailing newline to ``path``."""
    validate_entry()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
