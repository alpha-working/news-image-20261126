#!/usr/bin/env python3
"""Publish the 26 November 2026 news picture for make.fun.

The bounty asks for one image at /output/entry.png. This program
places the committed picture there. It touches no network and uses
only the standard library, so every run leaves identical bytes.
"""

import os
import pathlib
import sys


def publish() -> int:
    target_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    picture = pathlib.Path(__file__).resolve().parent / "entry.png"
    if not picture.exists():
        sys.stderr.write("entry.png is missing beside main.py\n")
        return 1
    payload = picture.read_bytes()
    if payload[:8] != b"\x89PNG\r\n\x1a\n":
        sys.stderr.write("entry.png is not a PNG file\n")
        return 1
    destination = target_dir / "entry.png"
    destination.write_bytes(payload)
    destination.chmod(0o644)
    if destination.read_bytes() != payload:
        sys.stderr.write("written picture differs from the committed one\n")
        return 1
    sys.stdout.write(f"published {destination} ({len(payload)} bytes)\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(publish())
