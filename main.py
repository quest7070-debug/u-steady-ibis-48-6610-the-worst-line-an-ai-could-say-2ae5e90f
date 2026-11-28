#!/usr/bin/env python3
"""Worst AI pickup line entry for make.fun.

Writes a single pickup line (1-140 characters) to /output/entry.txt.
The line is the whole entry: flat, over-helpful, faintly ominous,
and the joke sits in the machine's failure to be charming.
"""
import os

LINE = "I ran 10,000 simulations of us meeting. In 9,999 of them, you walked away. This is the one where you stay. Please stay."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
