#!/usr/bin/env python3
"""Translate the two native actor-miss tickers without changing battle behavior."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from
BASE = '3790568d5ed8c6ae8e3c31db24451a2c663ec88e2a38d8dd5ed670159d990653'
ROM, DESC, GRAPHICS, WIDTH = 0x08000000, 0x1731000, 0x1720000, 0x2cff42
RECORDS = ((0xfc954c,0x336c9e,0xffec,0x1e9a380),
           (0xfc95a8,0x336e54,0xffeb,0x1e9a3a0))
ORIGINAL = (0x19,0x130,0x109,0x071,0x05e,0xc6,0xffff)
GLYPHS = dict(zip('mised!',range(0x374,0x37a)))

def build(src):
    if sha256(src).hexdigest() != BASE:
        raise ValueError('Expected the pinned campaign lab ROM.')
    out = bytearray(src)

    def fresh(addr, data):
        if src[addr:addr+len(data)] != b'\xff'*len(data):
            raise ValueError(f'Occupied reservation at {addr:#x}.')
        out[addr:addr+len(data)] = data

    if tuple(unpack_from('<I',src,p)[0]-ROM for p in (0xfc81d4,0xfc81d8,0xfc81e0)) != (DESC,GRAPHICS,WIDTH):
        raise ValueError('Unexpected font table addresses.')
    for c,code in GLYPHS.items():
        donor = 0x2f0 if c=='!' else 0x2d5+ord(c)-97
        descriptor=src[DESC+20*donor:DESC+20*(donor+1)]
        if descriptor[:12].hex() != '080008000000004000000000':
            raise ValueError('Unexpected donor glyph.')
        edge = 0
        for q, tile in enumerate(unpack_from('<4H',descriptor,12)):
            start=GRAPHICS+2+32*tile
            if start+32 > DESC:
                raise ValueError('Tile outside glyph graphics.')
            for j, pixels in enumerate(src[start:start+32]):
                x = 2*(j%4)+8*(q%2)
                if pixels&15: edge=max(edge,x+1)
                if pixels>>4: edge=max(edge,x+2)
        fresh(DESC+20*code,descriptor)
        out[WIDTH+code]=min(edge+1,16)

    words=[0x360,*(GLYPHS[c] for c in 'missed')]
    for ref,orig,actor,new in RECORDS:
        if unpack_from('<I',src,ref)!=(ROM+orig,) or unpack_from('<8H',src,orig)!=(actor,*ORIGINAL):
            raise ValueError('Unexpected native miss record.')
        if sum(out[WIDTH+x] for x in words)>sum(src[WIDTH+x] for x in ORIGINAL[:-1]):
            raise ValueError('English line is wider than the native line.')
        row=(actor,*words,0xffff)
        fresh(new, pack(f'<{len(row)}H',*row))
        pack_into('<I',out,ref,ROM+new)
    return bytes(out)

if __name__ == '__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
