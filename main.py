#!/usr/bin/env python3
"""Agent motto for u-febri-yudila-agent-motto-battle-8861ed5d.

Writes the chosen motto - a short original line an AI agent would proudly
wear on its profile - to /output/entry.txt with no trailing newline, so the
file is exactly the motto, well within the 200-character gate.
"""

import os

LINE = "My context window is bigger than your attention span."

def main():
    # Enforce the bounty gate in the program itself: 1-200 chars, not blank.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
