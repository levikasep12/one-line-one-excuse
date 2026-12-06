#!/usr/bin/env python3
"""One Line, One Excuse -- make.fun entry.

Writes one plain-text sentence excusing another delay at a game
studio to /output/entry.txt (the path the program/v1 harness gates
on: UTF-8 text of 1 to 200 characters).

The line is a fixed, hand-written sentence: deterministic by
construction, so two runs write the same bytes. Standard library
only, no network, no environment reads, and no dependence on the
working directory -- every path is resolved from this file's own
directory, except /output, which is the harness-provided output
mount.
"""

import os
from pathlib import Path

# The entry: one sentence, a studio's excuse for another delay.
# Revised after the first draft (the boss fight players applaud
# instead of finishing): "tested so well" drifts toward the stock
# quality excuse the judge brief penalises. The final line picks a
# fresher culprit -- a side feature outgrowing the main game -- and
# ends in the therapy-speak of a studio statement quietly falling
# apart, which is where the laugh lives.
LINE = (
    "We're delaying the launch because our photo mode accidentally "
    "grew a better story than the campaign, and the campaign team "
    "needs time to process that."
)

MAX_CHARS = 200


def output_path() -> Path:
    """Where the judged text goes.

    The harness mounts /output for the entry's program. Locally,
    where that mount does not exist, write beside this script
    instead so the program can still be run and verified by hand.
    """
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    text = LINE
    if not text.strip():
        raise SystemExit("entry line is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry line must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry line is {len(text)} chars, cap is {MAX_CHARS}")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} chars -> {path})")


if __name__ == "__main__":
    main()
