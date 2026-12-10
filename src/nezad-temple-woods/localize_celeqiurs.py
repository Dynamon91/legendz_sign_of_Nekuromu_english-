#!/usr/bin/env python3
"""Clean the Celeqiurs Woods banner and match the short menu name."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from

BASE = '103e11662d6e508078f14e1e9c9590cb1349436622d9af22af21719bbf420e74'
ROM = 0x08000000
TABLE = 0x18d1800
FIELD_TABLE = 0x17ac800
FIELD_NAME = FIELD_TABLE + 21*12 + 4
RESERVED = 0x1e96ad0

def field_glyph(c):
    return 0xa4+ord(c)-65 if c.isupper() else 0x2d5+ord(c)-97

def build(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError('Expected the verified Muspel victory development ROM.')
    if unpack_from('<I', source, 0xbe030) != (ROM + TABLE,):
        raise ValueError('Unexpected arrival lookup table.')
    expected = (0x08280c72, 0x0828046c, 0x08280c82)
    candidates = [TABLE+i*12 for i in range(87)
                  if unpack_from('<3I', source, TABLE+i*12) == expected]
    if len(candidates) != 1:
        raise ValueError('Expected exactly one Celeqiurs Woods arrival row.')
    title = tuple(0 if c == ' ' else 0xa4+ord(c)-65 for c in 'CELEQIURS WOODS')
    start = expected[2]-ROM
    if unpack_from('<17H', source, start-2) != (0xffff, *title, 0xffff):
        raise ValueError('Unexpected native English banner.')
    out = bytearray(source)
    pack_into('<I', out, candidates[0], expected[2]-2)
    if unpack_from('<I', source, 0xc2464) != (ROM + FIELD_TABLE,):
        raise ValueError('Unexpected field Command table.')
    old_name = 0x17aced0
    stock = tuple(map(field_glyph, 'Celekias')) + (0xffff,)
    if (unpack_from('<I', source, FIELD_NAME) != (ROM + old_name,) or
        unpack_from('<9H', source, old_name) != stock):
        raise ValueError('Unexpected field Command label.')
    short = 'Celeqiurs'  # The native Command slot accepts at most 12 glyphs.
    payload = pack('<10H', *map(field_glyph, short), 0xffff)
    if source[RESERVED:RESERVED + len(payload)] != b'\xff' * len(payload):
        raise ValueError('Field label reservation is occupied.')
    out[RESERVED:RESERVED + len(payload)] = payload
    pack_into('<I', out, FIELD_NAME, ROM + RESERVED)
    return bytes(out)

if __name__ == '__main__':
    p = ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('output', type=Path)
    args = p.parse_args()
    patched = build(args.source.read_bytes())
    with args.output.open('xb') as f:
        f.write(patched)
    print(sha256(patched).hexdigest())
