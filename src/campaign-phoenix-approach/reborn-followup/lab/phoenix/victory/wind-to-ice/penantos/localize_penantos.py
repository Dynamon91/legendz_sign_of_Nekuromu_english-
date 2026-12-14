#!/usr/bin/env python3
"""Align the Penantos arrival title with the field menu and hide its duplicate Japanese subtitle."""
import argparse
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

BASE = '3790568d5ed8c6ae8e3c31db24451a2c663ec88e2a38d8dd5ed670159d990653'
ROWS = (
    (0x18D1A58, (0x08281126, 0x0828065E, 0x0828113C), 'PINANGTOS GEYSER', 'PENANTOS GEYSER', 0x1000A40),
)
ROM = 0x08000000

def glyphs(title):
    return [0 if c == ' ' else 0xA4 + ord(c) - ord('A') for c in title]

def build(src):
    if sha256(src).hexdigest() != BASE:
        raise ValueError('Expected the pinned Phoenix campaign build.')
    out = bytearray(src)
    for row, native, old_title, new_title, free in ROWS:
        if unpack_from('<3I', src, row) != native:
            raise ValueError(f'Unexpected pointers for {old_title}.')
        old = native[2] - ROM
        fp = f'<{len(old_title) + 2}H'
        if unpack_from(fp, src, old - 2) != (0xFFFF, *glyphs(old_title), 0xFFFF):
            raise ValueError(f'Unexpected original title: {old_title}.')
        data = [0xFFFF, *glyphs(new_title), 0xFFFF]
        size = 2 * len(data)
        if src[free:free + size] != b'\xff' * size:
            raise ValueError('Reserved title area is not empty.')
        pack_into(f'<{len(data)}H', out, free, *data)
        pack_into('<3I', out, row, ROM + free, native[1], ROM + free + 2)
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
