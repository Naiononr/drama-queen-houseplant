#!/usr/bin/env python3
"""Drama Queen Houseplant -- one-line neglected-houseplant complaint writer.

Entry for the make.fun competition
``u-adzinsyariif-drama-queen-houseplant-8e43dba3`` ("Drama Queen Houseplant").

The task: write a single short line of text -- the most dramatic, funniest
line a houseplant nobody has watered could say -- to ``/output/entry.txt``.
The gate requires UTF-8 text of 1 to 140 characters, not only white space.

The line
---------
    Day 47: you watered the lawn, the car, your ego — and the plastic
    plant. Me, the one thing that can't walk to a tap: not a drop.

Why this line: it is on-subject (a first-person complaint from a
houseplant that has not been watered, the neglect named in the line
itself: "Day 47", "not a drop"), it raises the stakes through open
accusation and outright betrayal (the owner waters everything else --
the lawn, the car, his own ego, and even a plastic plant that needs no
water at all -- while the real plant is left to die), it earns its
laugh through absurd precision (Day 47, the itemised list) and a
deadpan turn at the end ("not a drop"), it keeps one clear voice
throughout (a plant with a genuine grievance, counting the days), and
it finds a fresh angle (the owner watering a fake plant while the real
one dies, plus the plant as the one thing in the house that physically
cannot walk to a tap) rather than a stock "I'm so thirsty" note.

Determinism: the line is a fixed string. No clock, no randomness, no
network, no environment, no files read. Two runs write byte-identical
output.
"""

import os

LINE = (
    "Day 47: you watered the lawn, the car, your ego \u2014 "
    "and the plastic plant. Me, the one thing that can't walk to a tap: not a drop."
)


def output_dir():
    """Where entry.txt goes: OUTPUT_DIR, else /output, else ./output."""
    env = os.environ.get("OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output")


def main():
    text = LINE
    if not (1 <= len(text) <= 140):
        raise SystemExit(
            "line is %d characters, must be 1-140" % len(text)
        )
    if not text.strip():
        raise SystemExit("line must not be only white space")
    text.encode("utf-8")  # gate requires UTF-8 text
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    # No trailing newline: the file holds exactly the line, so its
    # character count is the line's character count.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
