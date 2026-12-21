#!/usr/bin/env python3
"""Validate the entry line against the bounty gate and judge brief."""

import os
import tempfile
from pathlib import Path

import main


def check() -> None:
    line = main.LINE
    assert 1 <= len(line) <= 180, len(line)
    assert line.strip() == line and "\n" not in line
    assert "AI stocks" in line and "Bitcoin" in line
    assert "outperform" in line and "12 months" in line
    with tempfile.TemporaryDirectory() as tmp:
        os.environ["MAKEFUN_OUTPUT_DIR"] = tmp
        first = main.emit().read_bytes()
        second = main.emit().read_bytes()
        assert first == second, "output must be deterministic"
        assert Path(tmp, "entry.txt").read_text(encoding="utf-8") == line + "\n"
    print(f"OK: {len(line)} characters, deterministic, both sides named")


if __name__ == "__main__":
    check()
