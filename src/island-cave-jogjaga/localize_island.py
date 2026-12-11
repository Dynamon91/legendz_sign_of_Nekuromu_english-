#!/usr/bin/env python3
"""Hide duplicate Japanese subtitles for Island Cave and Jogjaga Islands."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

BASE = '95bc18f283ed37d87071495d5c90745f97a2d5e501ec3cc60a15cfca6235ebaa'
ROWS = (
    (0x18d18a8, (0x08280b4c, 0x082803e4, 0x08280b58), 'ISLAND CAVE'),
    (0x18d1980, (0x08280e3c, 0x08280520, 0x08280e52), 'JOGJAGA ISLANDS'),
)

def build(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError('Expected the verified Volcano trial development build.')
    out = bytearray(source)
    for row, native, title in ROWS:
        if unpack_from('<3I', source, row) != native:
            raise ValueError(f'Unexpected banner row for {title}.')
        off = native[2] - 0x08000000
        glyphs = tuple(0 if c == ' ' else 0xa4+ord(c)-65 for c in title)
        if unpack_from(f'<{len(glyphs)+2}H', source, off-2) != (0xffff, *glyphs, 0xffff):
            raise ValueError(f'Unexpected English banner for {title}.')
        pack_into('<I', out, row, native[2]-2)
    return bytes(out)

if __name__ == '__main__':
    p = ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('output', type=Path)
    a = p.parse_args()
    result = build(a.source.read_bytes())
    with a.output.open('xb') as f:
        f.write(result)
    print(sha256(result).hexdigest())