#!/usr/bin/env python3
"""Write one honest excuse for a missed deadline."""

from pathlib import Path

EXCUSE_LINE = (
    "Honestly? I built a dashboard to track this deadline, "
    "colour-coded its progress bar, and presented it in standup "
    "— the only thing still at 0% was the work itself."
)

OUTPUT_PATH = Path("/output/entry.txt")


def emit_excuse() -> None:
    # Keep the entry a single UTF-8 line within the bounty limit.
    assert "\n" not in EXCUSE_LINE
    assert 1 <= len(EXCUSE_LINE) <= 280
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(EXCUSE_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit_excuse()
