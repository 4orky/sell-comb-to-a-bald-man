#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — make.fun entry.

Writes a single sales line to /output/entry.txt. The line is a fixed,
hand-written string: no randomness, no network, no input. Deterministic
by construction: the same bytes every run.
"""

import os

ENTRY = "Scuba set, $89 — desert-tested, camel-approved, tank included. Water sold separately."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
