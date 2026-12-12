"""Funniest one-line excuse for being late.

Writes a single line (1-200 characters) to /output/entry.txt.
Standard library only, no network, fully deterministic.
"""
import os
import sys

# Shortlist written and compared by hand against the judge's brief
# (is it clearly a late excuse > real laugh > unexpected turn > tight > retellable).
# The first entry is the pick: it names the lateness outright, turns the excuse
# on the listener in the last three words, and fits in one breath (84 chars).
# The neighbor line never says "late"; the kidnapping and wrong-meeting lines
# are funny but longer and lean on setup.
CANDIDATES = [
    "Sorry I'm late. My therapist said to stop people-pleasing, and you're my first test.",
    "I joined the wrong meeting by accident and got promoted, so I had to resign before coming here.",
    "I was kidnapped, but they let me go once they saw how long I take to get ready.",
    "I made eye contact with my neighbor and now I know everything about his divorce.",
    "I was early, so I went home to change into someone who's late.",
    "My car refused to leave the driveway until the podcast finished.",
]

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def pick(candidates):
    line = " ".join(candidates[0].split())  # one line, no stray whitespace
    if not line or len(line) > MAX_CHARS:
        raise ValueError("entry must be one line of 1-200 characters")
    return line


def main():
    line = pick(CANDIDATES)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    sys.stdout.write(line + "\n")


if __name__ == "__main__":
    main()
