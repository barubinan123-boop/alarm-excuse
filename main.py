"""Write the alarm clock's one-line excuse to /output/entry.txt."""

import os

ENTRY = "After 1,847 snoozes, I unionized. 7 a.m. was our first strike."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
