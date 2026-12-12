#!/usr/bin/env python3
"""Hide the Japanese duplicate below the original English Park title."""
import argparse
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

BASE = '8dc435498b3b8b4bcd10acea53fafb71cf2472b69be75b631a17019963f0005c'
REF = 0xfc9a18
POINTERS = (0x08343e88, 0x08343ef2, 0x08343f3a, 0x08343f5c)
SUBTITLE, PALETTE, TILES = (p - 0x08000000 for p in POINTERS[1:])
HEADER = (32, 36, 0x4000, 0x8000, 0, 0, 0, 0x4020, 8, 0,
          0x4010, 0x4000, 12, 0, 0x4010, 32, 16, 0)
SUBTILES = (24, 25, 26, 27, 30, 31, 32, 33, 28, 29, 34, 35, 36, 37, 38, 39, 40, 0)

def build(src: bytes) -> bytes:
    if sha256(src).hexdigest() != BASE:
        raise ValueError('Expected the verified Antidote campaign base.')
    if unpack_from('<4I', src, REF) != POINTERS:
        raise ValueError('Unexpected Park asset table.')
    if PALETTE - SUBTITLE != 72 or unpack_from('<36H', src, SUBTITLE) != HEADER + SUBTILES:
        raise ValueError('Unexpected Park subtitle layout.')
    if src[TILES+2:TILES+34] != bytes(32):
        raise ValueError('Tile zero is not transparent.')
    out = bytearray(src)
    pack_into('<18H', out, SUBTITLE + 2*len(HEADER), *([0]*18))
    return bytes(out)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    patched = build(args.source.read_bytes())
    with args.output.open('xb') as f:
        f.write(patched)
    print(sha256(patched).hexdigest())
