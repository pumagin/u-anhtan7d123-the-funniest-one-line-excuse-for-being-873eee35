#!/usr/bin/env python3
"""Write one punchy one-line excuse for being late to work.

Revised thinking: the first draft ended flat ("would not give them
back") -- no twist, just a delay. The payoff now lands as a ransom
negotiation settled in raisins: specific, absurd, and faintly like a
workplace negotiation, which is exactly the register a late employee
would blurt out. Everything before the payoff is setup with concrete
details (8:47, neighbor's toddler, toy oven) so the last three words
carry the laugh, and the whole line stays speakable in one breath.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late: at 8:47 my neighbor's toddler hid my keys "
    "in his toy oven and ransomed them back for three raisins."
)


def check_gate(text: str) -> None:
    """Mirror the sealed gate: UTF-8, one line, 1-140 characters."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    check_gate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
