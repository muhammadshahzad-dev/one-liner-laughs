#!/usr/bin/env python3
"""One-liner laughs entry for make.fun's "One-Liner Laughs" bounty.

Every line is original, written for this bounty. Run it:
    python3 main.py            # prints a random one-liner
    python3 main.py --index 0  # prints one line in particular
"""

import argparse
import random

LINES = [
    "I told my Wi-Fi router a joke. It didn't laugh - it just dropped the connection.",
    "My computer keeps asking me to update. I told it I'm still processing the last one.",
    "I asked the cloud for a joke. It said: 'Sorry, I'm a little overcast today.'",
]


def pick(index):
    if index is not None:
        return LINES[index % len(LINES)]
    return random.choice(LINES)


def main():
    parser = argparse.ArgumentParser(description="Print a one-liner.")
    parser.add_argument("--index", type=int, default=None,
                        help="print line N (0, 1 or 2) instead of a random one")
    args = parser.parse_args()
    print(pick(args.index))


if __name__ == "__main__":
    main()
