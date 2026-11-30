"""Funniest excuse for skipping a meeting — make.fun entry.

The joke: deadpan fake precision. The invite lists 23 people, the
speaker claims to have "done the math", and the punchline is the
absurdly precise 4.3% improvement that skipping supposedly brings.
No elaborate story, just one confident, quantified excuse.
"""

import os

TEXT = "Sorry — I saw 23 people on the invite and did the math: skipping improves the meeting by 4.3%."

MAX_LEN = 140
OUTPUT_PATH = "/output/entry.txt"


def check_len(text: str) -> None:
    """Ensure the entry fits the bounty gate: 1-140 characters, not blank."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_LEN:
        raise ValueError(f"entry is {len(text)} chars, max is {MAX_LEN}")


def save_line(text: str, path: str = OUTPUT_PATH) -> None:
    """Write the entry as a single line, no trailing newline."""
    check_len(text)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main() -> None:
    save_line(TEXT)
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        round_trip = f.read()
    assert round_trip == TEXT, "round-trip mismatch"
    print(TEXT)
    print(f"Wrote {len(TEXT)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
