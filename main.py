#!/usr/bin/env python3
"""Entry point for news-image-20261206 (rev3).

Copies the pre-rendered news.png (next to this file) to the output
directory as entry.png. Standard library only; never runs other
programs and never writes into the repository.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "news.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
