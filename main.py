"""Entrypoint: copy the pre-rendered front page to the output directory.

The image is rendered at build time by draw_image.py; this script only
copies the finished file, so every run produces byte-identical output.
Standard library only.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "news.png")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    dst = os.path.join(outdir, "entry.png")
    shutil.copyfile(src, dst)
    got = os.path.getsize(dst)
    want = os.path.getsize(src)
    if got != want:
        raise SystemExit("copy mismatch: %d bytes, expected %d" % (got, want))
    print("wrote %s (%d bytes)" % (dst, got))


if __name__ == "__main__":
    main()
