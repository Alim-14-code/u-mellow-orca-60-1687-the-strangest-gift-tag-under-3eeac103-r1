#!/usr/bin/env python3
"""Biscuit Settles the Roast.

Writes one original fictional Christmas gift tag to entry.txt in
MAKEFUN_OUTPUT_DIR, OUTPUT_DIR, or /output: Biscuit holds Dad's left
slipper as collateral for the roast, offers socks, and keeps the
gravy boat silent. Python 3, stdlib only; deterministic, no network.
"""

import os

ENTRY = (
    "To Dad, from Biscuit: your left slipper was collateral for the roast. "
    "Take the socks, and the gravy boat stays silent."
)


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    if (
        not 1 <= len(ENTRY) <= 120
        or "\n" in ENTRY
        or "\r" in ENTRY
        or not ENTRY.strip()
    ):
        raise ValueError("entry must be one non-blank line of 1-120 characters")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
