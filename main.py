#!/usr/bin/env python3
"""The funniest one-line excuse for being late."""
import os
from pathlib import Path

LINE = (
    "Sorry I'm late; my alarm clock and I are in a committed relationship "
    "where it lies and I believe it every morning."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
