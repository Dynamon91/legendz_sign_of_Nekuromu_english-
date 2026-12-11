#!/usr/bin/env python3
"""Retain the original Twin Peaks banner and hide the duplicate subtitle."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

BASE = 'e1028d3323984faa3a9c3b2e072ca9875ab4b45e8ce0b88be3ac9794b9128dc8'
ROW = 0x18d19f8
POINTERS = (0x08280fde, 0x082805d4, 0x08280fec)

def build(src):
    if sha256(src).hexdigest()!=BASE:
        raise ValueError('Expected the verified Mydous quarantine build.')
    assert unpack_from('<3I',src,ROW)==POINTERS
    codes=[0 if c==' ' else 0xa4+ord(c)-65 for c in 'TWIN PEAKS']
    assert unpack_from('<12H',src,0x280fea)==(0xffff,*codes,0xffff)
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
