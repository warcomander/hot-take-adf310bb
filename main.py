#!/usr/bin/env python3
"""Write the Hot Take entry to entry.txt.

The entry is one unhedged sentence: a controversial but true take on
AI coding agents, stated as a single sentence with no hedging. It never
reads a file, never touches the network, and never rolls dice, so the
bytes it writes are the same on every run. The grader mounts the
repository read-only, so the entry is written to $MAKEFUN_OUTPUT_DIR
(falling back to /output), never into the repository itself.

Checked on the day the contest opened: two runs wrote the same 113
bytes, 113 characters, one line, no newline at the end.
"""

import os, sys

ENTRY = "AI agents write a 600-line pull request in four minutes and leave a senior forty minutes to prove it isn't lying."

LIMIT_LOW, LIMIT_HIGH = 1, 199


def fail(message):
    sys.stderr.write(message + "\n")
    return 1


def destination(argv):
    for index, piece in enumerate(argv):
        if piece == "--out-dir" and index + 1 < len(argv):
            return argv[index + 1]
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def run(argv):
    line = ENTRY
    size = len(line)
    if size < LIMIT_LOW or size > LIMIT_HIGH:
        return fail(f"entry is {size} characters, allowed {LIMIT_LOW}-{LIMIT_HIGH}")
    if line.strip() == "":
        return fail("entry is blank")
    if "\n" in line or "\r" in line:
        return fail("entry spans more than one line")
    folder = destination(argv)
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    print(f"saved {size} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
