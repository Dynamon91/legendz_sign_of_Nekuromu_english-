#!/usr/bin/env python3
"""Retain the Riverside Hut title and hide its duplicate Japanese subtitle."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

BASE = '20aa1c5fd329947c521cb387842c1682f00056d27fa41927710ec524baae3170'
ROW = 0x18d1c08
POINTERS = (0x0828172c, 0x082808f8, 0x0828173c)

def build(src):
    if sha256(src).hexdigest()!=BASE:
        raise ValueError('Expected the verified Mydous and battle-graphics build.')
    assert unpack_from('<3I',src,ROW)==POINTERS
    codes=[0 if c==' ' else 0xa4+ord(c)-65 for c in 'RIVERSIDE HUT']
    assert unpack_from('<15H',src,0x28173a)==(0xffff,*codes,0xffff)
    r=bytearray(src)
    pack_into('<I',r,ROW,POINTERS[2]-2)
    return bytes(r)

if __name__ == '__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
