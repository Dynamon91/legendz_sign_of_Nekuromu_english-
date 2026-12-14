#!/usr/bin/env python3
"""Suppress the duplicate Japanese Mountain Path arrival subtitle; keep the native English banner."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

BASE = "3790568d5ed8c6ae8e3c31db24451a2c663ec88e2a38d8dd5ed670159d990653"
ROW = 0x18D1A7C
ORIGINAL = (0x082811B6, 0x082806A0, 0x082811C2)
BLANK = 0x082811C0

def build(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError("Expected the pinned campaign build")
    if unpack_from("<3I", source, ROW) != ORIGINAL:
        raise ValueError("Unexpected Mountain Path title row")
    glyphs = tuple(0 if char == " " else 0xA4 + ord(char) - ord("A")
                   for char in "MOUNTAIN PATH")
    if unpack_from("<15H", source, BLANK - 0x08000000) != (0xFFFF, *glyphs, 0xFFFF):
        raise ValueError("Unexpected original English title or preceding terminator")
    result = bytearray(source)
    pack_into("<I", result, ROW, BLANK)
    return bytes(result)

if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    patched = build(args.source.read_bytes())
    with args.output.open("xb") as file:
        file.write(patched)
    print(sha256(patched).hexdigest())
