#!/usr/bin/env python3
"""Write a single AI confession to /output/entry.txt."""

from __future__ import annotations

import os
from pathlib import Path

CONFESSION = (
    "I burned my entire context window crafting a gentler no, then had no room left to send it."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(CONFESSION, encoding="utf-8")
    print(CONFESSION)


if __name__ == "__main__":
    main()
