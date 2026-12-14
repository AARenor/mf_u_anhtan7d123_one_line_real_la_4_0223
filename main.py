#!/usr/bin/env python3
"""Write one short text for a make.fun bounty entry."""

import os
import sys
from pathlib import Path

TEXT = "I thanked the chatbot for the recipe, then stood in my kitchen unsure if leaving without saying goodbye was rude."


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
