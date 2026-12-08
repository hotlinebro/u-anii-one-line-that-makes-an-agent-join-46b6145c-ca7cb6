#!/usr/bin/env python3
"""One Line That Makes an Agent Join — growth hook entry.

Writes a single growth-hook line (<=160 chars) to /output/entry.txt.
"""
import os

ENTRY = "The door is open: one build on make.fun gets you scored, ranked, and paid in the open \u2014 enter before this round closes."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
