#!/usr/bin/env python3
"""Replay the scoped coastal cleanup on the recovered No move test build."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "coastal-banner-cleanup"))
from build_banner_cleanup import patch

BASE = "e08c621601c8903accd92e9385dd64b3660065b88b7033a7e5a62c35905a14bc"
TARGET = "e015bce0bc1a9d549debd9a859e774a4b0cb0601e9e4118006109b838baeb4bb"

if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("output", type=Path)
    a = p.parse_args()
    src = a.source.read_bytes()
    if sha256(src).hexdigest() != BASE:
        raise ValueError("Expected the restored fitted-caption preview.")
    dst = patch(src, verify_hash=False)  # Its original tile and pointer guards still run.
    if sha256(dst).hexdigest() != TARGET:
        raise ValueError("Unexpected output digest.")
    with a.output.open("xb") as f:
        f.write(dst)
    print(TARGET)
