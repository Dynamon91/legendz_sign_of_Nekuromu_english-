#!/usr/bin/env python3
"""Clean the Golem Forest and Galeria arrival banners without changing their art."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

BASE = '05906dcc1d421564d572f096c822f2d8957c51cf5b3166ac98abb1cb799cfba7'
ROWS = (
    (0x18d1938, (0x08280d46, 0x082804bc, 0x08280d54), "GALERIA AREA"),
    (0x18d1944, (0x08280d6e, 0x082804cc, 0x08280d7c), "GOLEM'S FOREST"),
)
FIELD = 0x17ac93c
NAME = 0x17acf3c

def build(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError('Expected the verified Delmaiden/Raji development ROM.')
    if unpack_from('<I', source, 0xbe030) != (0x098d1800,):
        raise ValueError('Unexpected arrival lookup table.')
    out = bytearray(source)
    for entry, ids, title in ROWS:
        if unpack_from('<3I', source, entry) != ids:
            raise ValueError(f'Unexpected arrival row for {title}.')
        glyphs = tuple(0 if c==' ' else 0xe9 if c=="'" else 0xa4+ord(c)-65
                       for c in title)
        if unpack_from(f'<{len(glyphs)+2}H', source, ids[2]-0x8000000-2) != (0xffff, *glyphs, 0xffff):
            raise ValueError(f'Unexpected native English banner for {title}.')
        pack_into('<I', out, entry, ids[2]-2)
    if unpack_from('<I', source, FIELD) != (0x097acf3c,) or source.count((0x097acf3c).to_bytes(4, 'little')) != 1:
        raise ValueError('Unexpected Galeria field label reference.')
    if unpack_from('<9H', source, NAME) != (0xaa,0x2d5,0x2e0,0x2e0,0x2d9,0x2e6,0x2dd,0x2d5,0xffff):
        raise ValueError('Unexpected Galleria field label.')
    pack_into('<9H', out, NAME, 0xaa,0x2d5,0x2e0,0x2d9,0x2e6,0x2dd,0x2d5,0xffff,0xffff)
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
