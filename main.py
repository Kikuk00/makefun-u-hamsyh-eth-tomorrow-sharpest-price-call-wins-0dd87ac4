#!/usr/bin/env python3
"""ETH Tomorrow — sharpest price call wins.

Writes the single sharpest one-to-two-sentence call on ETH for the next
trading day to /output/entry.txt. The call commits to a direction (climbs),
names one checkable catalyst (today's Fed rate decision lifting risk
appetite after the 15% rebound off the $1,247 weekend low), and pins the
invalidation to one exact price ($1,400).

Standard library only. No network, no secrets, no input files.
"""

import os
import re

ENTRY = (
    "ETH climbs tomorrow as today's Fed rate decision lifts risk appetite "
    "after the 15% rebound off the $1,247 weekend low; wrong if ETH "
    "trades below $1,400."
)

OUTPUT_PATH = "/output/entry.txt"

# The call must name exactly one invalidation price: the $1,400 level.
# The $1,247 weekend low is context for the rebound, not a second level,
# so only prices following the word "below" count as invalidation levels.
INVALIDATION_RE = re.compile(r"below \$([0-9,]+)")


def validate(text: str) -> None:
    """Check the entry meets the competition's call requirements."""
    if not 1 <= len(text) <= 240:
        raise SystemExit(f"entry length {len(text)} outside 1-240 characters")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    levels = INVALIDATION_RE.findall(text)
    if len(levels) != 1:
        raise SystemExit(f"expected exactly 1 invalidation level, found {levels}")
    if "climbs" not in text.lower():
        raise SystemExit("entry must commit to a direction")
    if "fed" not in text.lower():
        raise SystemExit("entry must name the catalyst")


def main() -> None:
    text = ENTRY.strip()
    validate(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
