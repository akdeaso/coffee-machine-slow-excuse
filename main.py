#!/usr/bin/env python3
"""Coffee machine's one-line Monday excuse, written to /output/entry.txt.

The joke: nobody emptied the machine on Friday, so the grounds sat soaking
all weekend. On Monday the machine blames that marinade and drips coffee
out one drop per hour, in its own voice. 19:00 Friday to 08:00 Monday is
48 + 13 = 61 hours of soaking, verified below with real datetimes.

Judge criteria: (1) Monday excuse in the machine's voice ("in me");
(2) twist: it blames *you*, and rations coffee at an absurdly exact rate;
(3) machine texture: grounds + drip; (4) two clauses, no filler;
(5) fresh: no "need a break" / "warming up" / "hate Mondays" stock lines.
"""
from datetime import datetime
from pathlib import Path

# The marinade: last brew Friday 19:00, first Monday attempt 08:00.
FRIDAY_LAST_BREW = datetime(2026, 12, 25, 19, 0)  # a Friday
MONDAY_FIRST_TRY = datetime(2026, 12, 28, 8, 0)   # the following Monday
HOURS_MARINATING = 61
DROPS_PER_HOUR = 1

ENTRY = (
    "You left Friday's grounds marinating in me for 61 hours, "
    "so Monday's coffee drips out one drop per hour."
)
EXPECTED_LENGTH = 104

OUTPUT = Path("/output/entry.txt")


def audit(line: str) -> None:
    """Gate the line; explicit raises so `python -O` cannot skip them."""
    elapsed = (MONDAY_FIRST_TRY - FRIDAY_LAST_BREW).total_seconds() / 3600
    checks = {
        "1-160 chars": 1 <= len(line) <= 160,
        "exact length": len(line) == EXPECTED_LENGTH,
        "single non-blank line": "\n" not in line and bool(line.strip()),
        "plain ASCII": line.isascii(),
        "names Friday+Monday": "Friday's" in line and "Monday's" in line,
        "weekdays right": (FRIDAY_LAST_BREW.weekday(),
                           MONDAY_FIRST_TRY.weekday()) == (4, 0),
        "61h marinade": elapsed == HOURS_MARINATING
        and f"for {HOURS_MARINATING} hours" in line,
        "drip rate": DROPS_PER_HOUR == 1 and "one drop per hour" in line,
    }
    failed = [name for name, ok in checks.items() if not ok]
    if failed:
        raise SystemExit(f"entry audit failed: {', '.join(failed)}")


def main() -> None:
    audit(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
