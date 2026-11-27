#!/usr/bin/env python3
"""Graded entrypoint for the make.fun news-image-20261126 entry.

Copies the pre-rendered entry.png (produced by render.py) into the
directory named by $MAKEFUN_OUTPUT_DIR (default /output).
Standard library only. No network, no randomness, no writes elsewhere.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        sys.stderr.write("entry.png missing next to main.py\n")
        return 1
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    shutil.copyfile(source, os.path.join(target_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
