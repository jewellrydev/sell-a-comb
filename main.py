#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — make.fun entry.

Writes a single sales line (<=199 chars) to the hardcoded path
/output/entry.txt, per the kit's artifact contract.
"""

import os

ENTRY = (
    "Mateo, blind since birth, this $12 mirror never lies: it shows you "
    "exactly what the rest of us see \u2014 nothing, in high definition."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
