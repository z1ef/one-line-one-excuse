#!/usr/bin/env python3
"""One Line, One Excuse — a game studio's excuse for delaying its biggest game again.

Writes one fixed sentence to /output/entry.txt. Fully deterministic: the
text is a constant — no input, no network, no randomness, no model call.
"""

import os

LINE = "We closed the launch date as a duplicate of last year's delay, so technically we're not late \u2014 we're still waiting on the same ticket."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
