#!/usr/bin/env python3
"""Apakah semua air sama? — one-line answer.

Writes the one-line answer to /output/entry.txt.

The line: "Tidak" up front, then the reason — air mata asin, air
kelapa manis — and the twist: what sets water apart is not its
formula (H2O is the same everywhere) but its "jalan hidup", the life
it has lived. That contrast (rumus vs. jalan hidup) is the joke:
water personified, each kind with its own biography. It is on
subject (answers whether all water is the same, and why), witty,
sharp, clear on first read, and fresh — no familiar water joke.

Pure Python 3 stdlib, fully deterministic: no network, no clock,
no randomness. The text is a fixed literal, so every run produces
byte-identical output.
"""

import os

# The entry: exactly 121 characters / 125 bytes, 19 words, one line,
# Bahasa Indonesia. Answer: no — tears are salty, coconut water is
# sweet; the formula is identical, the life path is what differs.
# The subscript 2 and em dash are each a single character.
ENTRY = (
    "Tidak: H\u2082O-nya sama, tapi air mata asin, air kelapa manis "
    "\u2014 yang membedakan air bukan rumusnya, melainkan jalan hidupnya."
)


def build_entry() -> str:
    """Return the single-line entry, enforcing the competition gate."""
    text = " ".join(ENTRY.split())
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    text = build_entry()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Self-check: what was written must read back byte-identical.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != text:
            raise RuntimeError("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()
