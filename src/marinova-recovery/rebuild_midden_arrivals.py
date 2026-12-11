#!/usr/bin/env python3
"""Remove only the Japanese duplicates on the two native ferry-route arrivals."""
import argparse
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

BASE = '6530a3bfad74a45443d929118baba67e4e7769ad5076cdd11b8d02638d8c99bc'
ROM = 0x08000000
TABLE = 0x18d1800
# Midden Village and Marinova Town: Japanese, alternate, English.
ROWS = ((4, 0x2809ba, 0x280336, 0x2809ce), (8, 0x280a5a, 0x280380, 0x280a68))

def build(src):
    if sha256(src).hexdigest() != BASE:
        raise ValueError('Expected the pinned coast-and-loot lab build.')
    if unpack_from('<I', src, 0xbe030)[0] != ROM + TABLE:
        raise ValueError('Unexpected arrival text table.')
    d = bytearray(src)
    for row, jp, kana, en in ROWS:
        at = TABLE + row * 12
        if unpack_from('<3I', src, at) != (ROM + jp, ROM + kana, ROM + en):
            raise ValueError(f'Unexpected labels in row {row}.')
        if src[en-2:en] != b'\xff\xff':
            raise ValueError(f'Unverified terminator in row {row}.')
        pack_into('<I', d, at, ROM + en - 2)
    return d

if __name__ == '__main__':
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument('source', type=Path)
    a.add_argument('output', type=Path)
    p = a.parse_args()
    out = build(p.source.read_bytes())
    with p.output.open('xb') as f:
        f.write(out)
    print(sha256(out).hexdigest())
