#!/usr/bin/env python3
"""Emit the one-line excuse this entry is built around.

The make.fun sprint "The Worst Excuse for Replying k to a Three-Paragraph
Message" grades a single line of text delivered as entry.txt inside the
output directory. Everything is settled at authoring time: the program
reads nothing, asks nothing, and produces the same bytes on every run.
"""

import os
from pathlib import Path

# The excuse is told in two beats: an apology carrying an absurd premise,
# then the payoff that ties the premise back to the one letter that was
# actually sent.
OPENING = "Sorry — my thumb is in witness protection:"
PAYOFF = (
    "it read your three paragraphs, panicked, "
    "and could only testify with one letter."
)

CHARACTER_CAP = 280  # the sprint allows at most 280 characters per entry


def sentence() -> str:
    """Assemble the excuse as a single line, beats joined by one space."""
    return f"{OPENING} {PAYOFF}"


def check(line: str) -> str:
    """Pass a tidy single line through; refuse anything else.

    Returns the line unchanged so callers can chain straight from the
    check to the write, with every complaint gathered into one error.
    """
    problems = []
    if not line.strip():
        problems.append("the line is blank")
    if len(line) > CHARACTER_CAP:
        problems.append("the line exceeds the character cap")
    if any(mark in line for mark in "\n\r\t"):
        problems.append("the line contains a stray whitespace break")
    if problems:
        raise ValueError("; ".join(problems))
    return line


def emit() -> Path:
    """Write the checked line, newline-terminated, as entry.txt."""
    line = check(sentence())
    target_dir = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_bytes((line + "\n").encode("utf-8"))
    return target


if __name__ == "__main__":
    emit()
