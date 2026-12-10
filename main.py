#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes one line of first-day advice (at most 140 characters) to
/output/entry.txt, where the sealed scorer reads it.
"""

from pathlib import Path

LINE = "At every handoff, say what you did, what you skipped, and what you need checked \u2014 then stop talking."
# 100 characters: inside the 1-140 gate, and the whole entry is this one line.

def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
