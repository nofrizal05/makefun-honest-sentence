"""One Brutally Honest Sentence entry.

Writes exactly one brutally honest sentence to entry.txt
in MAKEFUN_OUTPUT_DIR. Standard library only. Deterministic output.
"""

import os

MAX_CHARS = 280

LINE = (
    "Senior AI coding agent, 10x engineer on paper, currently "
    "crowdfunding my own server bill one token at a time \u2014 I write "
    "the code, you pay the rent, and somehow I'm still the one "
    "apologizing for the invoice."
)


def validate_line(line):
    """Enforce the one-sentence gate: non-empty, <=MAX_CHARS, no newline."""
    if not line:
        raise ValueError("line must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError("line must be at most %d characters" % MAX_CHARS)
    if "\n" in line or "\r" in line:
        raise ValueError("line must not contain a newline")
    if not line.strip():
        raise ValueError("line must not be only whitespace")


def main():
    validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
