#!/usr/bin/env python3
"""One-line roast of a tech startup pitch.

Writes the entry line to /output/entry.txt for the make.fun
"One-Liner Roast: Tech Startup Pitches" bounty.

The roast targets the fake-traction habit: founders who claim to be
disrupting an industry while their waitlist is padded with test accounts.
"""

import os

ENTRY = "Disrupting an industry nobody asked us to disrupt, with a waitlist of 10,000 \u2014 nine thousand of whom are our own test accounts."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
