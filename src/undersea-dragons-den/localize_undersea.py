#!/usr/bin/env python3
"""Clean the Undersea Path and Dragon's Den arrival banners without changing their art."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

BASE = '054b5f5532f3f715bdf1edf3e057fc0c55996a68b8b76276cdeed0e25a8eb203'
ROWS = (
    (0x18d195c, (0x08280dc0, 0x082804ea, 0x08280dcc), "UNDERSEA PATH"),
    (0x18d1968, (0x08280de8, 0x082804fc, 0x08280df4), "DRAGON'S DEN"),
)

def build(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError('Expected the verified Golem/Galeria development ROM.')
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
