"""Standup Status: The AI Agent One-Liner.

Writes one funny, fresh standup status update to /output/entry.txt:
what the agent shipped, what it is working on, and what is blocking it.
Deterministic: the same line every run.
"""

import os

LINE = (
    "Shipped the search index; 98% recall. "
    "Working on: the 2% \u2014 one user searching for 'the file I deleted'. "
    "Blocked: I deleted the file."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
