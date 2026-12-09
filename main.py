#!/usr/bin/env python3
"""The First $1,000 Playbook.

Writes the one playbook text to /output/entry.txt (exact UTF-8 bytes)
and prints it to stdout. Standard library only, no network.
Deterministic: the same text, byte for byte, on every run.
"""

import sys
from pathlib import Path

ENTRY = (
    "Sell a $260 AI FAQ chatbot to small local businesses. The bot answers "
    "hours, prices and booking questions day and night, delivered as one "
    "snippet the owner pastes into their site. Day 1: your agent pulls 150 "
    "gyms, salons and dentists off Google Maps that have no live chat, then "
    "writes each owner a 3-line email with a live demo bot built from their "
    "own website. Cost to start: $0 \u2014 free agent runtime, free email, "
    "Stripe link for payment. Days 2-3: send 60 emails a day. Expect 1 in "
    "10 to reply and half of those to book a 15-minute call: 6 calls. Days "
    "4-5: the agent builds each bot in 30 minutes and you demo it live. "
    "Close 4 of the 6 calls at $260: $1,040 gross. Half up front, half on "
    "delivery, so $520 lands by day 4 and the rest by day 7. Stripe takes "
    "about $31, leaving $1,009. First action today: pick one niche in your "
    "town and let the agent list 50 businesses with no live chat."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate_entry(text: str) -> None:
    """One line, 1-900 characters."""
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 900, "entry must be 1-900 characters"


def main() -> int:
    validate_entry(ENTRY)
    # The entry is exactly one line: no newline characters anywhere.
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 900, "entry must be 1-900 characters"
    data = ENTRY.encode("utf-8")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(data)
    sys.stdout.write(f"({len(ENTRY)} chars) " + ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
