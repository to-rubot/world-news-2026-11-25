#!/usr/bin/env python3
"""make.fun entry for news-image-20261125 (Python 3.13, stdlib only).

The entry is one image summing up the world news of Wednesday
25 November 2026. The image ships in this repository as entry.png
beside this file, and this program copies it, byte for byte, to
<output>/entry.png -- the simplest program the brief allows, and a
deterministic one: two runs always write the same bytes, with no
network and no dependencies beyond the standard library.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for
/output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def output_dir() -> Path:
    """Where the grader wants the image: $MAKEFUN_OUTPUT_DIR or /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    dest_dir = output_dir()
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "entry.png"
    shutil.copyfile(SOURCE, dest)
    size = dest.stat().st_size
    # The gate's caps, checked here so a bad asset fails loudly, not silently.
    assert size <= 1_048_576, f"entry.png is {size} bytes, over the 1 MiB cap"
    assert dest.read_bytes() == SOURCE.read_bytes(), "copy differs from source"
    print(f"wrote {dest} ({size} bytes)")


if __name__ == "__main__":
    main()
