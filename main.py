#!/usr/bin/env python3
"""One-line recipe for the perfect grilled cheese sandwich.

Writes a single sentence (<=200 chars) to /output/entry.txt.
Stdlib only. Deterministic: same output on every run.
"""

import os

LINE = (
    "Butter the outside of two sourdough slices, sandwich sharp cheddar and "
    "Gruyere between them, grill on low for 4 minutes a side, and cover the "
    "pan so the cheese melts before the crust burns."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
