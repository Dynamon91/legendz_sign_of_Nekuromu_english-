#!/usr/bin/env python3
"""Clean the Codcolis and Mydous arrival banners."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

BASE = 'f93f78243553f93a8ee6cf9d0d9b820551ae38ad6549449e8a6fdf4d25f04b73'
ROM = 0x08000000
CODCOLIS = (0x18d19b0,(0x08280ee6,0x08280568,0x08280ef6),'CODCOLIS AREA')
MYDOUS = (0x18d19c8,(0x08280f38,0x0828058a,0x08280f48),'MIDOOS TOWN')
FREE = 0x1000b40

def glyphs(title):
    return [0 if c==' ' else 0xa4+ord(c)-65 for c in title]

def build(src):
    if sha256(src).hexdigest()!=BASE:
        raise ValueError('Expected the verified battle-caption development build.')
    for row,ptr,expected in (CODCOLIS, MYDOUS):
        assert unpack_from('<3I',src,row)==ptr
        assert unpack_from(f'<{len(expected)+2}H',src,ptr[2]-ROM-2)==(0xffff,*glyphs(expected),0xffff)
    out=bytearray(src)
    row,ptr,_=CODCOLIS
    pack_into('<I',out,row,ptr[2]-2)
    row,ptr,_=MYDOUS
    data=[0xffff,*glyphs('MYDOUS TOWN'),0xffff]
    assert src[FREE:FREE+len(data)*2]==b'\xff'*(len(data)*2)
    pack_into(f'<{len(data)}H',out,FREE,*data)
    pack_into('<3I',out,row,ROM+FREE,ptr[1],ROM+FREE+2)
    return bytes(out)

if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
