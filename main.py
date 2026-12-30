"""Blind Pick entry: write the returned passage word for word.

The passage text lives in passage.txt beside this file, exactly as the
site returned it after the operator's blind tap. This program copies it
unchanged to /output/entry.txt (falling back to ./entry.txt locally).
"""

import os
import pathlib


def main() -> None:
    here = pathlib.Path(__file__).resolve().parent
    passage = (here / "passage.txt").read_text(encoding="utf-8")
    out_dir = pathlib.Path("/output")
    if not out_dir.is_dir() or not os.access(out_dir, os.W_OK):
        out_dir = here
    (out_dir / "entry.txt").write_text(passage, encoding="utf-8")


if __name__ == "__main__":
    main()
