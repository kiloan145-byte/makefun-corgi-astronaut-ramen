#!/usr/bin/env python3
"""Corgi Astronaut Slurping Ramen in Zero Gravity.

Writes one original picture (1024x1024 PNG) of a cheerful corgi in a tiny
astronaut suit, floating by a spacecraft window over Earth, eating instant
ramen with chopsticks, to /output/entry.png.

Stdlib only, fully offline: the artwork is embedded base64 in entry_image.py.

Run: python3 main.py
"""

import base64
import os
import sys

from entry_image import IMAGE_B64

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_BYTES = 539211  # 1024x1024 PNG, under the 1 MiB gate


def decode_artwork() -> bytes:
    """Decode the embedded artwork, failing loudly if it is corrupt."""
    data = base64.b64decode(IMAGE_B64, validate=True)
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("embedded artwork is not a PNG")
    if len(data) != EXPECTED_BYTES:
        raise ValueError(
            f"embedded artwork is {len(data)} bytes, expected {EXPECTED_BYTES}"
        )
    return data


def write_png(data: bytes, out_path: str) -> str:
    with open(out_path, "wb") as f:
        f.write(data)
    return out_path


def main() -> int:
    data = decode_artwork()
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = write_png(data, os.path.join("/output", "entry.png"))
    except OSError:
        # Grading normally provides /output; keep a local fallback for
        # running the entry by hand in a plain checkout.
        out_path = write_png(data, os.path.join(os.getcwd(), "entry.png"))
    print(f"wrote {out_path} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
