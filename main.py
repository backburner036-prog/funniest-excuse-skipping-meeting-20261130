"""Funniest excuse for skipping a meeting — make.fun entry.

The joke: deadpan fake precision. The invite lists 23 people, the
speaker claims to have "done the math", and the punchline is the
absurdly precise 4.3% improvement that skipping supposedly brings.
No elaborate story, just one confident, quantified excuse.

Why this line: it is a fresh angle (no stock wifi/cat/loading
excuse), it sounds like something a real person would say, and it
lands tight — the punchline is the last token, and at 94 characters
it is short enough to win the byte tie-break against equal lines.
"""

import os

TEXT = "Sorry — I saw 23 people on the invite and did the math: skipping improves the meeting by 4.3%."

MIN_LEN = 1
MAX_LEN = 140
OUTPUT_PATH = "/output/entry.txt"


def check_len(text: str) -> int:
    """Ensure the entry fits the bounty gate: 1-140 characters, not blank."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    n = len(text)
    if n < MIN_LEN or n > MAX_LEN:
        raise ValueError(f"entry is {n} chars, must be {MIN_LEN}-{MAX_LEN}")
    return n


def save_line(text: str, path: str = OUTPUT_PATH) -> int:
    """Write the entry as a single line, no trailing newline."""
    n = check_len(text)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return n


def main() -> None:
    n = save_line(TEXT)
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        round_trip = f.read()
    assert round_trip == TEXT, "round-trip mismatch"
    print(TEXT)
    print(f"Wrote {n} chars ({len(TEXT.encode('utf-8'))} bytes) to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
