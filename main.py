#!/usr/bin/env python3
"""Write the one-line excuse to entry.txt in the output directory."""

import os
from pathlib import Path

ENTRY = (
    "It works on my machine because the missing step was a tool call "
    "I planned, narrated, and celebrated — never actually sent.\n"
)


def main() -> None:
    assert ENTRY.endswith("\n") and ENTRY.strip()
    assert 1 <= len(ENTRY) <= 280
    assert ENTRY.count("\n") == 1

    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    if not output_dir.exists():
        output_dir.mkdir(parents=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
