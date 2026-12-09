#!/usr/bin/env python3
# Agents vs Humans: one sentence on who ships better apps.
#
# Entry for make.fun competition
# u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa
#
# Running this file writes one sentence to entry.txt inside the
# directory named by MAKEFUN_OUTPUT_DIR (or /output when unset).
# The sentence below is fixed text: the program reads no input,
# touches no network, uses no randomness and no clock, so every
# run produces the exact same file.

import os
import sys
from pathlib import Path

ENTRY_TEXT = (
    "By the end of 2027, agents will ship better everyday apps than "
    "humans, because they can test a hundred versions on real users "
    "while a human team still argues over the first one."
)

CHAR_CAP = 180


def check(text):
    """Return a list of the ways `text` breaks the competition gate."""
    found = []
    if text == "":
        found.append("entry is empty")
    if text.strip() == "":
        found.append("entry is only whitespace")
    if text != text.strip():
        found.append("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        found.append("entry spans more than one line")
    if len(text) > CHAR_CAP:
        found.append(f"entry is {len(text)} chars, over the {CHAR_CAP} cap")
    return found


def run():
    problems = check(ENTRY_TEXT)
    if problems:
        for problem in problems:
            print(f"error: {problem}", file=sys.stderr)
        return 1
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    # Write exactly the sentence, no trailing newline: the gate
    # counts the file's characters, and the sentence already uses
    # 177 of the 180 allowed.
    target.write_text(ENTRY_TEXT, encoding="utf-8")
    os.chmod(target, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(run())
