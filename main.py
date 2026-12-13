#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the one-line entry for the make.fun boss-line bounty.

The competition gate requires /output/entry.txt to be UTF-8 text of
1 to 200 characters, not only white space. The line below is a single
specific, no-consequences line addressed directly to a boss.
"""

import os

# Deterministic: no clock, no randomness, no network, no model calls.
LINE = (
    "You denied my raise for 'budget reasons,' then bought a standing desk "
    "for your empty office the same week \u2014 congrats, the desk got promoted "
    "and I got a motivational poster about patience."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip()
    assert "\n" not in LINE
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
