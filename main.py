#!/usr/bin/env python3
"""Write the Wi-Fi router's one-line excuse to /output/entry.txt.

The line is told in the router's own voice: too many devices moved in,
the smart fridge took the laptop's IP lease, and the router's green
light evicted the laptop so the yoghurt could stay online. It is one
English line of 137 characters, inside the 1-200 character gate, with
no trailing newline.
"""

import os

LINE = (
    "I didn't drop you: 47 devices moved in, the fridge took your IP "
    "lease, and my green light evicted your laptop to keep the yoghurt online."
)


def self_test(line):
    """Assert the competition gate before writing anything."""
    assert 1 <= len(line) <= 200, "line must be 1-200 characters"
    assert "\n" not in line and "\r" not in line, "line must be one line"
    assert line == line.strip() and line, "no surrounding whitespace"
    assert not line.endswith("\n"), "no trailing newline"
    # Concrete router detail must be present, per the judge brief.
    for detail in ("47 devices", "IP lease", "green light"):
        assert detail in line, f"missing router detail: {detail}"


def main():
    self_test(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "written entry must match the line exactly"
    self_test(written)


if __name__ == "__main__":
    main()
