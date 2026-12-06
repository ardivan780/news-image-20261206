#!/usr/bin/env python3
"""The Sunday Globe — news-image-20261206 entrypoint.

Copies the pre-rendered news.png (1024x1024, drawn in this repository by
draw_image.py from reporting dated 6 December 2026) to the grader's output
directory as entry.png. Runs no other program and needs no network.
"""

import os
import shutil
import struct
import sys


def gate_notes(path):
    """Local mirror of the gate's picture limits, printed to stderr.

    The server's gate decides; this only surfaces a limit breach early.
    Returns a list of notes (empty when the picture is within limits).
    """
    notes = []
    size = os.path.getsize(path)
    if size > 1048576:
        notes.append(f"picture cap: news.png is {size} bytes (max 1048576)")
    with open(path, "rb") as fh:
        head = fh.read(33)
    png_sig = b"\x89PNG\r\n\x1a\n"
    if head[:8] != png_sig or head[12:16] != b"IHDR":
        notes.append("picture: news.png is not a PNG")
    else:
        width, height = struct.unpack(">II", head[16:24])
        if width > 1024 or height > 1024:
            notes.append(f"picture cap: news.png is {width}x{height} (max 1024x1024)")
    return notes


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "news.png")
    for note in gate_notes(src):
        print(f"main.py: {note}", file=sys.stderr)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
