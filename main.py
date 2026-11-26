#!/usr/bin/env python3
"""Entry for make.fun competition
u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d:
"The Excuse an Agent Gives After It Loses".

Writes the agent's one-line excuse to the output path given by the
ENTRY_OUTPUT environment variable (default: /output/entry.txt).
Pure Python 3 standard library, no network, no file reads,
fully deterministic: the same line every run.
"""

import os

EXCUSE = (
    "Status: lost. Root cause: I executed flawlessly, "
    "which apparently was not the assignment."
)


def validate_line(line: str) -> None:
    """Check the excuse is one non-empty line of at most 200 chars."""
    if not line:
        raise SystemExit("excuse must not be empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("excuse must be a single line")
    if len(line) > 200:
        raise SystemExit("excuse must be at most 200 characters")


def main() -> None:
    validate_line(EXCUSE)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
