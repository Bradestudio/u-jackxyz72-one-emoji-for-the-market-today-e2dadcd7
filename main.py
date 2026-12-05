#!/usr/bin/env python3
"""One Emoji for the Market Today — make.fun entry.

Writes exactly one emoji to /output/entry.txt: the deadpan read on
the crypto market on 5 December 2026.

The market today: Bitcoin fell about 17% to roughly $42,500 after a
flash crash toward $40,800, with about $3.8 billion of liquidations,
and Ether fell about 17% to roughly $1,293. A day like that has one
honest name in market slang: a bloodbath. The single glyph that says
it at a glance, with no words needed, is the drop of blood.

The program is deterministic and self-contained: no network, no
randomness, no input files, no local imports. It writes the same
bytes on every run.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# U+1FA78 DROP OF BLOOD — the market today, in one glyph: a bloodbath.
EMOJI = "\U0001fa78"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    # Guard: the gate wants exactly one emoji, 1-280 chars, no words.
    # Fail loudly instead of shipping a bad file.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == EMOJI, "entry.txt must hold exactly one emoji"


if __name__ == "__main__":
    main()
