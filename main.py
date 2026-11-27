#!/usr/bin/env python3
"""One Emoji, One Dream Vacation — entry program.

Writes exactly one emoji to /output/entry.txt: the penguin.

The dream: an expedition to Antarctica to stand among the penguins —
the farthest, coldest, funniest trip on Earth, in a single glyph.
No beach, no plane, no postcard cliché: one waddling bird that says
"book the flight to the end of the world".

Standard library only. Deterministic: the same single emoji every run.
"""

import os

EMOJI = "\U0001F427"  # 🐧 penguin


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    # Self-check: refuse to exit quietly if the file is not exactly
    # the one emoji — a bad write must fail loudly, never ship.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != EMOJI:
        raise SystemExit(
            "entry.txt must hold exactly one emoji, got %r" % written
        )


if __name__ == "__main__":
    main()
