#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off — make.fun bounty entry.

Writes the excuse, exactly one sentence, to ``entry.txt`` in the output
directory (``$MAKEFUN_OUTPUT_DIR`` when set, otherwise ``/output``) and
prints the same line to stdout.

Rationale: the excuse works because it is specific, visual, and
self-deprecating without being crude — a funeral procession is a real,
universally understood delay, and the hesitation to overtake the hearse
turns a traffic jam into a small moral dilemma the reader instantly gets.
It stays polite, believable, and funny in one breath, which is exactly what
a one-line excuse needs.

Rejected candidates, kept here so the choice stays deliberate:

- "My alarm didn't go off." — too generic; anyone could say it.
- "There was traffic." — true, but flat and forgettable.
- "I got stuck behind a hearse and it felt rude to pass it." — close, but
  "funeral procession" sets the scene better than "hearse" alone, and
  "wrong to overtake" lands the joke more cleanly than "rude to pass".
"""

import os

ENTRY = "I got stuck behind a funeral procession and it felt wrong to overtake the hearse."


def check_gate(line: str) -> None:
    """Refuse any line that would fail the bounty gate."""
    if not line.strip():
        raise SystemExit("gate failed: entry is blank")
    if line != line.strip():
        raise SystemExit("gate failed: entry has leading or trailing whitespace")
    if len(line) > 140:
        raise SystemExit("gate failed: entry exceeds 140 characters")
    if "\n" in line or "\r" in line:
        raise SystemExit("gate failed: entry must be a single line")


def main() -> None:
    check_gate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
