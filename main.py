"""Sofa Fluff Denial entry: the official press conference.

A golden retriever, wearing the exploded cushion fluff like a wig,
faces a cluster of microphones in front of the wrecked sofa and
declines to comment. The finished 1024x1024 picture ships beside
this file as entry.png; this program copies it, byte for byte,
into the output directory the harness provides.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        raise FileNotFoundError(f"entry picture missing beside main.py: {source}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output_dir / "entry.png")


if __name__ == "__main__":
    main()
