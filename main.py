"""The Honest Excuse — writes one line to /output/entry.txt.

The excuse: a worker who was performatively responsive about a deadline
all week while confusing messages about the work with the work itself.
"""

import os
import sys

# The joke turns on one confession: the speaker performed responsiveness
# about the deadline (answering every message fast) instead of doing the
# work, and only noticed the substitution when the deadline arrived.
ENTRY = (
    "Sorry, I answered every message about this deadline in under a "
    "minute all week \u2014 I just confused being responsive about the "
    "work with actually doing the work, right up until it was due."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Assert the competition gate plus the one-line brief.

    Gate: UTF-8 text of 1 to 280 characters, not only whitespace.
    Brief: a single line that reads as one excuse to a boss.
    """
    assert isinstance(text, str), "entry must be a string"
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1-280"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text == text.strip(), "entry must not have surrounding whitespace"
    assert text.endswith("."), "entry should land as one finished sentence"
    assert "deadline" in text.lower(), "entry must name the missed deadline"
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    validate(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", OUTPUT_PATH)
    directory = os.path.dirname(out_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
