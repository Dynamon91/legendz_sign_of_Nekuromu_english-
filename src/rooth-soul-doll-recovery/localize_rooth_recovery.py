#!/usr/bin/env python3
"""Suppress duplicate Japanese arrival labels, retaining native English art."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

BASE = 'a0c3ef00f252ed5ec943411a834422359c54edc2c1e1c60ada191d9eb093ac60'
ROM = 0x08000000
TABLE = 0x18d1800
ROWS = (
    (23, (0x08280cca, 0x0828048c, 0x08280cd6), 'ROOTH AREA'),
    (25, (0x08280d1c, 0x082804ae, 0x08280d28), 'LAKESIDE HOUSE'),
)

def build(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError('Expected the verified Celeqiurs Woods development ROM.')
    if unpack_from('<I', source, 0xbe030) != (ROM + TABLE,):
        raise ValueError('Unexpected arrival lookup table.')
    out = bytearray(source)
    for row, expected, title in ROWS:
        entry = TABLE + row * 12
        if unpack_from('<3I', source, entry) != expected:
            raise ValueError(f'Unexpected arrival row for {title}.')
        glyphs = tuple(0 if c == ' ' else 0xa4 + ord(c) - 65 for c in title)
        pos = expected[2] - ROM - 2
        if unpack_from(f'<{len(glyphs)+2}H', source, pos) != (0xffff, *glyphs, 0xffff):
            raise ValueError(f'Unexpected native English banner for {title}.')
        pack_into('<I', out, entry, expected[2] - 2)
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
