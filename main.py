#!/usr/bin/env python3
"""The Funniest Lazy One-Liner.

Writes one line, a joke about being lazy, to /output/entry.txt.
Deterministic, offline, standard library only.

The line gives laziness a concrete, specific witness: a Roomba with a
daily schedule, a job, and a sense of purpose -- everything its owner
lacks. The laugh lands on the last words: the laziest person in the
house is being judged by a vacuum cleaner, the one machine that
actually shows up to work.

Line polish (creative-writing-craft): trio of three concrete nouns
(schedule, job, purpose) sets up the turn; the em-dash pivots to the
payoff; "feeling judged" keeps the likably lazy voice instead of a
try-hard quip; no filler words left to cut.
"""

import os

LINE = (
    "My Roomba has a daily schedule, a job, and a sense of purpose "
    "\u2014 it cleans the house while I sit here feeling judged by a "
    "vacuum cleaner."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert LINE.strip(), "line must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
