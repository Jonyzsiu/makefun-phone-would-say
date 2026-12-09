"""The Funniest Thing Your Phone Would Say.

Writes one line, in the phone's own voice, to /output/entry.txt.
The line is deterministic: every run writes the exact same bytes.
"""

import os

LINE = (
    "I've been at 1% for four hours. I'm not dying \u2014 "
    "I'm just finding out how fast you move when you actually care."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check the entry against the gate: 1-200 chars, one line, not blank."""
    if not isinstance(text, str):
        return False
    if not text.strip():
        return False
    if len(text) < 1 or len(text) > 200:
        return False
    if "\n" in text or "\r" in text:
        return False
    return True


def main():
    if not validate(LINE):
        raise ValueError("LINE fails the gate: must be one line of 1-200 chars")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Self-check: what landed on disk must be exactly the validated line.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE + "\n" or not validate(written.rstrip("\n")):
        raise ValueError("wrote entry.txt but its content failed re-validation")


if __name__ == "__main__":
    main()
