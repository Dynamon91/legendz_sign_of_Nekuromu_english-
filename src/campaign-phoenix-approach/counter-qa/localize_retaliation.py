#!/usr/bin/env python3
"""Port the native English retaliation ticker to the current campaign build."""
import argparse
import hashlib
import struct
from pathlib import Path

BASE = "50418d46d09ee01f02c29322834c8fc6dbde274aaf69222c7bd95db159d9d83d"
POINTER = 0xfc9564
COUNTER_REFERENCE = 0xfc95f0
ENGLISH_COUNTER = 0x09736032


def build(rom: bytes) -> bytes:
    if hashlib.sha256(rom).hexdigest() != BASE:
        raise ValueError("Expected the pinned campaign build; no output written")
    if (struct.unpack_from("<I", rom, POINTER) != (0x08336d12,)
        or struct.unpack_from("<I", rom, COUNTER_REFERENCE) != (ENGLISH_COUNTER,)
        or struct.unpack_from("<6H", rom, 0x336d12) != (12, 6, 4, 12, 0xc6, 0xffff)):
        raise ValueError("Unexpected counter resources")
    return rom[:POINTER] + struct.pack("<I", ENGLISH_COUNTER) + rom[POINTER + 4:]


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("base", type=Path)
    p.add_argument("output", type=Path)
    a = p.parse_args()
    patched = build(a.base.read_bytes())
    with a.output.open("xb") as f:
        f.write(patched)
    print(hashlib.sha256(patched).hexdigest())
