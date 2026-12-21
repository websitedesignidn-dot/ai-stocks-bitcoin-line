#!/usr/bin/env python3
"""Emit the one-line AI-stocks-versus-Bitcoin call for the next 12 months.

The line commits to AI stocks: both sides burn electricity, but only
one of them turns that input into customer invoices, while the other
depends on fresh inflows to lift its price.
"""

import os
from pathlib import Path

LINE = (
    "AI stocks will outperform Bitcoin over the next 12 months: "
    "AI turns electricity into invoices, while Bitcoin turns it "
    "into a price chart and a prayer for inflows."
)


def emit() -> Path:
    # The sealed gate accepts 1..180 characters; fail loudly if a
    # future edit ever pushes the call past the limit.
    assert 1 <= len(LINE) <= 180, f"entry line is {len(LINE)} characters"
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
