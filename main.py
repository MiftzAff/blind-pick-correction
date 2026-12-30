#!/usr/bin/env python3
"""Copy the sealed passage beside this file verbatim to the output."""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "passage.txt")
    if os.path.isdir("/output"):
        dst = "/output/entry.txt"
    else:
        dst = os.path.join(".", "entry.txt")
    parent = os.path.dirname(dst)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Byte-for-byte copy only: the passage is sealed, so this program
    # never opens, parses, or reformats its contents.
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
