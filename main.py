#!/usr/bin/env python3
"""Empty Mug, 3 PM: The Refill Text.

Writes one witty text message (under 159 characters) that an empty desk
coffee mug would send its owner at 3 PM, begging for an afternoon refill,
to /output/entry.txt.

The mug has been empty since the morning standup, long enough to name
its coffee rings. Gerald, the most optimistic ring, still believes a
refill is coming -- but Gerald is a stain, so his judgment is suspect.
"""

import os

TEXT = (
    "3 PM. Empty since standup, I've named my coffee rings. "
    "Gerald swears you'll refill me, but Gerald is a stain. "
    "Prove him right before I defect to the kettle."
)


def main() -> None:
    if not 1 <= len(TEXT) <= 159:
        raise ValueError(f"text must be 1-159 characters, got {len(TEXT)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    print(f"wrote {len(TEXT)} characters to /output/entry.txt")
    print(TEXT)


if __name__ == "__main__":
    main()
