#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

The line: "By September 2027, an AI agent will close its first $1 billion
crypto trade alone — and the human who hired it will take the credit."
Why it wins: it commits to a checkable outcome (first $1B autonomous
crypto trade), a date (September 2027), and a sting in the tail — the
human takes the credit. Crypto and AI compound in one sentence: the
trade is the crypto event, the agent is the AI event, and the credit
theft is the human story. 132 characters, inside the 1-200 gate.
"""
import os
from pathlib import Path

LINE = (
    "By September 2027, an AI agent will close its first $1 billion "
    "crypto trade alone — and the human who hired it will take the credit."
)


def main() -> None:
    text = LINE.strip()
    assert "\n" not in text, "entry must be one line"
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, gate needs 1-200"
    assert text.strip(), "entry must not be only whitespace"
    assert "2027" in text, "prediction must name the year 2027"
    assert "crypto" in text.lower(), "prediction must name crypto"
    assert "AI agent" in text, "prediction must name the AI actor"
    assert text.endswith("."), "entry must end with a full stop"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    assert written == text, "round-trip mismatch"
    assert len(written) == len(text), "char count changed on round-trip"
    print(f"wrote {len(text)} characters to {target}")


if __name__ == "__main__":
    main()
