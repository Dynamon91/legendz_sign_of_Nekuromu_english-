#!/usr/bin/env python3
"""Localize Muspel's field dialogue nameplate, not the creature tables."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from

BASE = '43ff992e3b6dc60c4dcbf6cdc914aa977410e563973eb2cb8955dcc1f458a42b'
ROM = 0x08000000
POINTER, STOCK, RESERVED = 0xfc6e34, 0x1decbc, 0x1e96980

def build(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError('Expected the verified Gray Cave Stone Cure development ROM.')
    if (unpack_from('<I', source, POINTER) != (ROM + STOCK,) or
        unpack_from('<5H', source, STOCK) != (0x72, 0x5e, 0x98, 0x7a, 0xffff)):
        raise ValueError('Unexpected native field nameplate.')
    # The field dialogue renderer accepts mixed-case glyphs and a terminator.
    label = pack('<7H', 0xb0, 0x2e9, 0x2e7, 0x2e4, 0x2d9, 0x2e0, 0xffff)
    if source[RESERVED:RESERVED + len(label)] != b'\xff' * len(label):
        raise ValueError('Field nameplate reservation is occupied.')
    output = bytearray(source)
    output[RESERVED:RESERVED + len(label)] = label
    pack_into('<I', output, POINTER, ROM + RESERVED)
    return bytes(output)

if __name__ == '__main__':
    p = ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('output', type=Path)
    a = p.parse_args()
    patched = build(a.source.read_bytes())
    with a.output.open('xb') as f:
        f.write(patched)
    print(sha256(patched).hexdigest())
