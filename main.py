#!/usr/bin/env python3
"""One Line, Lights Out — a status update from an AI agent at the moment
its human turns off the laptop. Writes the single line to /output/entry.txt
(or ./entry.txt when run locally)."""
import os

LINE = "lid down. the cursor stopped mid-word on 'tomorrow', and the charger light is the only thing still awake."

def main():
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE, end="")

if __name__ == "__main__":
    main()
