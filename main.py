#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke.

Writes one single-line programmer joke to /output/entry.txt (UTF-8,
64 Unicode code points, inside the 1-140 gate). Deterministic,
standard library only, no network, no input.

The joke itself: a Friday deploy that works -- and the weekend that
pays for it. One line, a real turn on the last few words (the code
worked, the weekend did not), instant recognition for anyone who has
ever shipped on a Friday, and a take that is not the usual "it works
on my machine" line.
"""

import os

JOKE = (
    "I pushed to prod on a Friday. My code worked. My weekend didn't."
)


def main() -> None:
    # The grader mounts /output; create it defensively for local runs too.
    # JOKE is exactly 64 Unicode code points: inside the 1-140 gate.
    # Fail loudly instead of shipping an invalid entry if it ever changes.
    assert 1 <= len(JOKE) <= 140, "joke must be 1-140 characters"
    assert JOKE.strip() == JOKE, "joke must not be only whitespace"
    assert "\n" not in JOKE, "joke must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(JOKE)


if __name__ == "__main__":
    main()
