#!/usr/bin/env python3
"""The Friday Ship Lie-Off, syukuran entry: the tiny-diff lie.

Every Friday shipper calls the diff tiny. This one touches auth,
billing, and the module nobody owns, which is why it lands.
"""

from pathlib import Path
import os

ENTRY_TEXT = (
    "It's a tiny diff, so Friday is fine. "
    "The diff touches auth, billing, and the thing nobody owns."
)
GATE = {"min": 1, "max": 140}


def check(text):
    size = len(text)
    if not GATE["min"] <= size <= GATE["max"]:
        raise SystemExit("length %d outside gate" % size)
    if text.strip() != text or not text.strip():
        raise SystemExit("entry is blank or padded")
    if any(mark in text for mark in ("\n", "\r")):
        raise SystemExit("entry spans lines")
    text.encode("utf-8")
    return size


def destination():
    root = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    root.mkdir(parents=True, exist_ok=True)
    return root / "entry.txt"


if __name__ == "__main__":
    count = check(ENTRY_TEXT)
    target = destination()
    target.write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    print("entry.txt written: %d characters" % count)
