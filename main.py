#!/usr/bin/env python3
"""Write one beginner-friendly one-liner to the entry output file."""

import os
from pathlib import Path

JOKE = "My printer only jams when I am late, proof it has been reading my calendar."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
