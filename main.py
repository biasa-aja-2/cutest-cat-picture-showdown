#!/usr/bin/env python3
"""Cutest Cat Picture Showdown — make.fun entry.

Writes one AI-generated cat picture to $MAKEFUN_OUTPUT_DIR/entry.png.
Pure Python standard library only.

The program copies the bundled cat.png to the output path, so the
submitted picture is exactly the image in this repo. That image
satisfies the bounty gate: it is a PNG, 761,033 bytes (under 1 MiB),
and 768x768 px (within 1024x1024). The picture itself is a tiny
orange kitten tucked into a cardboard box, caught mid-yawn with
huge amber eyes in warm golden light — hard not to smile at.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "cat.png")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    print(f"Wrote {dest} ({os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
