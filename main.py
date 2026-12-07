#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — Make.fun one-liner entry.

Writes the entry text to /output/entry.txt.
Deterministic, no network, no input files.
"""

import os

ENTRY = "Bitcoin closes 7 December at $44,731: after the $59,000-to-$40,833 washout, buyers defended the $42,939 low and short-covering is grinding price back toward the $45,028 December 5 close, stalling just under it."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

# Verified locally: entry is 210 chars, 1 line, byte-identical across runs.
