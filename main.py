"""Grandpa's Funniest One-Liner - round 2 polish entry.

Writes one deterministic grandpa text (1-200 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt, exactly as the program/v1 harness expects.

Candidate lines drafted fresh in this session (win method: submit only
the sharpest - most specific, freshest angle, surprising twist, tightest
wording, best fit to the judge brief):

1. CHOSEN: "The fridge texted me a list of all 38 things inside it.
   I replied 'mind your business.' Your grandma says I'm now feuding
   with an appliance. -Grandpa"
   Why: a modern-tech mishap in the same specificity/surprise class
   that scored well in round 1, but a brand-new scene. The concrete
   count (38) makes it feel like a real text, replying to the fridge
   is a believable grandpa confusion, and "feuding with an appliance"
   lands the twist in the last three words with grandma as referee,
   which keeps the warmth the judge brief rewards.

2. REJECTED: "The restaurant menu was a QR code, so I pointed my
   phone at the waiter until he brought soup. It worked twice.
   -Grandpa"
   Why rejected: funny image, but the waiter logic reads cartoonish
   rather than like a genuine grandpa text, and QR-menu confusion is
   a well-worn angle.

3. REJECTED: "Your mother says my new hearing aids connect to my
   phone. Now I can ignore 214 people in high definition. -Grandpa"
   Why rejected: tight and specific, but hearing-aid selective
   listening is a familiar trope and the punchline is colder -
   ignoring family - where the brief rewards warmth.
"""

import os
from pathlib import Path

LINE = (
    "The fridge texted me a list of all 38 things inside it. "
    "I replied 'mind your business.' "
    "Your grandma says I'm now feuding with an appliance. -Grandpa"
)


def check(line: str) -> str:
    """Hold the line to the gate: one line of 1-200 characters."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, gate is 1-200")
    if "\n" in line or not line.strip():
        raise ValueError("line must be a single non-blank line")
    return line


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(check(LINE), encoding="utf-8")


if __name__ == "__main__":
    main()
