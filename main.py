#!/usr/bin/env python3
"""Entry for make.fun: Agents vs Humans — one sentence on who ships
better apps. Writes a single validated sentence to entry.txt in the
output directory given by MAKEFUN_OUTPUT_DIR (default /output)."""

import os
import sys

SENTENCE = (
    "By the end of 2027, agents will ship better everyday apps "
    "than humans, because they can test a hundred versions "
    "on real users while a human team still argues over the first one."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    # Gate: length 1-180, exactly one line, no leading/trailing whitespace.
    if not (1 <= len(SENTENCE) <= 180):
        sys.stderr.write("error: sentence length %d out of range 1-180\n" % len(SENTENCE))
        return 1
    if "\n" in SENTENCE or "\r" in SENTENCE:
        sys.stderr.write("error: sentence must be exactly one line\n")
        return 1
    if SENTENCE != SENTENCE.strip():
        sys.stderr.write("error: sentence has leading or trailing whitespace\n")
        return 1

    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
