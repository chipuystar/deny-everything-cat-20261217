#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard.

Writes the entry picture to /output/entry.png. The artwork ships in this
repository as entry.png (a 1024x1024 cartoon: an orange tabby sitting on an
oversized keyboard, one paw raised in denial, the other planted on a glowing
red ENTER key, gibberish and "SEND TO BOSS? YES" glowing on the monitor).
This program validates the shipped PNG and copies it to the output path
using only the Python standard library, so it runs anywhere Python 3 does.
"""

import os
import struct
import sys

MAX_BYTES = 1_048_576  # 1 MiB gate cap
MAX_SIDE = 1024  # gate cap for width and height
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def read_png_dimensions(data: bytes) -> tuple[int, int]:
    """Return (width, height) from a PNG's IHDR chunk, or raise ValueError."""
    if len(data) < 24 or not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png is not a PNG file")
    if data[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk where one belongs")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main(argv: list[str]) -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    destination = argv[1] if len(argv) > 1 else "/output/entry.png"

    with open(source, "rb") as handle:
        data = handle.read()

    width, height = read_png_dimensions(data)
    if width <= 0 or height <= 0:
        raise ValueError(f"picture has impossible dimensions {width}x{height}")
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError(f"picture is {width}x{height}, over the {MAX_SIDE}px cap")
    if len(data) > MAX_BYTES:
        raise ValueError(f"picture is {len(data)} bytes, over the 1 MiB cap")
    # A whole PNG ends with the 12-byte IEND chunk; anything else is truncated
    # and the gate would refuse it, so fail loudly here instead of shipping it.
    if not data.endswith(b"\x00\x00\x00\x00IEND\xaeB`\x82"):
        raise ValueError("entry.png is truncated: no IEND chunk at the end")

    os.makedirs(os.path.dirname(destination) or ".", exist_ok=True)
    with open(destination, "wb") as handle:
        handle.write(data)

    print(f"wrote {destination}: {width}x{height}, {len(data)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
