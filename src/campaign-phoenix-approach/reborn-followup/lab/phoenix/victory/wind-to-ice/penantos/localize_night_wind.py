#!/usr/bin/env python3
"""Localize both stock Night Wind name references on the pinned campaign lab ROM."""
import argparse
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from

BASE = '3790568d5ed8c6ae8e3c31db24451a2c663ec88e2a38d8dd5ed670159d990653'
SOURCE = (0x003bf18a, 0x003bf19a)
ROW = 0x003bfdd0
RESERVE = 0x01000a80
ROM = 0x08000000
OLD = pack('<8H', 0x66, 0x53, 0x65, 0x54, 0x53, 0x7f, 0x8f, 0xffff)

def build(src):
    if sha256(src).hexdigest() != BASE:
        raise ValueError('Expected the pinned campaign build.')
    if any(src[i:i+len(OLD)] != OLD for i in SOURCE):
        raise ValueError('Unexpected Japanese name record.')
    stock = tuple(ROM + i for i in SOURCE) + (0x083bf1aa, 0x083bf1c6)
    if unpack_from('<4I', src, ROW) != stock:
        raise ValueError('Unexpected move record.')
    label = 'Night Wind'
    glyphs = [0 if c == ' ' else 0xa4+ord(c)-65 if c.isupper() else 0x2d5+ord(c)-97 for c in label]
    encoded = pack(f'<{len(glyphs)+1}H', *glyphs, 0xffff)
    if src[RESERVE:RESERVE+len(encoded)] != b'\xff'*len(encoded):
        raise ValueError('Name storage is occupied.')
    out = bytearray(src)
    out[RESERVE:RESERVE+len(encoded)] = encoded
    pack_into('<2I', out, ROW, ROM+RESERVE, ROM+RESERVE)
    return bytes(out)

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('output', type=Path)
    a = p.parse_args()
    patched = build(a.source.read_bytes())
    with a.output.open('xb') as f:
        f.write(patched)
    print(sha256(patched).hexdigest())
