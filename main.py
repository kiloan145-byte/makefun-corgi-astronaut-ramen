#!/usr/bin/env python3
"""Corgi Astronaut Slurping Ramen in Zero Gravity.

Writes one original picture (1024x1024 PNG) of a cheerful corgi in a tiny
astronaut suit, floating by a spacecraft window over Earth, eating instant
ramen with chopsticks, to /output/entry.png.

Stdlib only, fully offline: the artwork is embedded base64 in entry_image.py.
"""

import base64
import os
import sys

from entry_image import IMAGE_B64


def main() -> int:
    data = base64.b64decode(IMAGE_B64)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.png")
        with open(out_path, "wb") as f:
            f.write(data)
    except OSError:
        out_path = os.path.join(os.getcwd(), "entry.png")
        with open(out_path, "wb") as f:
            f.write(data)
    print(f"wrote {out_path} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
