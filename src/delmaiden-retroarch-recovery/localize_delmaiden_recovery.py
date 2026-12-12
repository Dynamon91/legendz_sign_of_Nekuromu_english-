#!/usr/bin/env python3
"""Clean the Delmaiden banner and localize Raji’s speaker name."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from

BASE = '5843e14ed90c9c24411815870d0e799d77c60f72097f9f9bf16d5f36778e4a19'
ARRIVAL = 0x18d1920
FIELD = 0x17ac924
NAME = 0x17acf12
SPEAKER = 0xfc6e94
RAJI = 0x1e96bc0

def build(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError('Expected the verified Rooth/Lakeside development ROM.')
    if unpack_from('<3I', source, ARRIVAL) != (0x08280cec, 0x0828049a, 0x08280cfe):
        raise ValueError('Unexpected Delmaiden banner row.')
    title = tuple(0 if c == ' ' else 0xa4+ord(c)-65 for c in 'DELMAIDEN TOWN')
    if unpack_from('<16H', source, 0x280cfc) != (0xffff, *title, 0xffff):
        raise ValueError('Unexpected stock English banner.')
    if unpack_from('<I', source, FIELD) != (0x097acf12,) or source.count(pack('<I', 0x097acf12)) != 1:
        raise ValueError('Unexpected field label reference.')
    if unpack_from('<10H', source, NAME) != (0xa7,0x2d9,0x2e6,0x2e1,0x2d5,0x2dd,0x2d8,0x2d9,0x2e2,0xffff):
        raise ValueError('Unexpected field name.')
    out = bytearray(source)
    pack_into('<I', out, ARRIVAL, 0x08280cfc)
    pack_into('<H', out, NAME+4, 0x2e0)
    label = pack('<5H', 0xb5, 0x2d5, 0x2de, 0x2dd, 0xffff)
    if unpack_from('<I', source, SPEAKER) != (0x081dedce,):
        raise ValueError('Unexpected Japanese speaker pointer.')
    if unpack_from('<4H', source, 0x1dedce) != (0x78, 0x87, 0xc1, 0xffff):
        raise ValueError('Unexpected Japanese Raji label.')
    if source[RAJI:RAJI+len(label)] != b'\xff' * len(label):
        raise ValueError('Raji name reservation is occupied.')
    out[RAJI:RAJI+len(label)] = label
    pack_into('<I', out, SPEAKER, 0x08000000 + RAJI)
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
