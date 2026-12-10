"""Remove duplicate Japanese from Prairies, Cave, Seventh Shrine, and Seaside Path."""
from __future__ import annotations

import argparse
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

BASE_HASH = '6278a146890506b15fe3f1893d4a8ebd1568941cfe59fb1a8bdb69cf6dbb7ff6'
ROM = 0x08000000
TERRAINS = (
    (0x33d810, 16, 'fc5a3aee5359d82ede5671bb6b3f71e689f2879cdad053cc72375d9f569a6b19'), # Prairies
    (0x33ebf6, 17, '16dad65b5e17746e1ddd69f29b83fceafdfcc60718549c0b8e8917de42352c66'), # Cave
)
ARRIVAL_REF = 0xbe030
ARRIVAL_TABLE = 0x18d1800
# table row, Japanese kanji pointer, alternate kana pointer, English pointer, terminator
ARRIVALS = (
    (5, 0x2809e6, 0x28034c, 0x2809f2, 0x2809f0), # Seventh Shrine
    (6, 0x280a10, 0x28035e, 0x280a1e, 0x280a1c), # Seaside Path
)


def patch(src: bytes, verify_hash=True) -> bytearray:
    if verify_hash and sha256(src).hexdigest() != BASE_HASH:
        raise ValueError('Expected the integrated Legendz ROM baseline.')
    if unpack_from('<I', src, ARRIVAL_REF)[0] != ROM + ARRIVAL_TABLE:
        raise ValueError('Unexpected field arrival banner table pointer.')
    out = bytearray(src)
    # Blank the Japanese-only gameplay OBJ tiles, preserving all layout,
    # palette, English title, icons, and meter data. Cave's right-most
    # lower sprite cell is already blank and has no tile in this asset.
    for offset, count, digest in TERRAINS:
        n=count*32
        if sha256(src[offset:offset+n]).hexdigest() != digest:
            raise ValueError(f'Unexpected terrain subtitle tiles at {offset:#x}.')
        out[offset:offset+n]=b'\0'*n
    # This is the existing arrival-only table. Redirect the duplicate
    # Japanese lines to their own terminators, with zero changes to
    # pointer order, layout, alternate kana, or the English headers.
    for row, jp, kana, en, empty in ARRIVALS:
        at = ARRIVAL_TABLE + row*12
        if unpack_from('<3I', src, at) != (ROM+jp,ROM+kana,ROM+en):
            raise ValueError(f'Unexpected field arrival labels for row {row}.')
        if src[empty:empty+2] != b'\xff\xff' or empty+2 != en:
            raise ValueError(f'No verified empty label for row {row}.')
        pack_into('<I', out, at, ROM+empty)
    return out


if __name__ == '__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('source',type=Path);a.add_argument('output',type=Path)
    p=a.parse_args()
    with p.output.open('xb') as f:f.write(patch(p.source.read_bytes()))
