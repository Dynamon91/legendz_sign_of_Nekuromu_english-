#!/usr/bin/env python3
"""Translate the poison damage ticker without touching status or damage logic."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from

BASE = '41a7ad0965199c4faf58cf42bb363e5b764f04870f898d51cbe73441d2dfa4e7'
ROM = 0x08000000
REF, ORIGINAL, TEXT = 0xfc97dc, 0x33780a, 0x1e9a200
D, G, W = 0x1731000, 0x1720000, 0x2cff42
LABEL = 'Poison!'

def build(src: bytes) -> bytes:
    if sha256(src).hexdigest() != BASE:
        raise ValueError('Expected the verified Park development base.')
    if unpack_from('<I', src, REF) != (ROM+ORIGINAL,) or unpack_from('<6H', src, ORIGINAL) != (0x103,0x19,0xf9,0xfa,0xc6,0xffff):
        raise ValueError('Unexpected Japanese poison ticker record.')
    if tuple(unpack_from('<I', src, p)[0]-ROM for p in (0xfc81d4,0xfc81d8,0xfc81e0)) != (D,G,W):
        raise ValueError('Unexpected battle font tables.')
    out = bytearray(src)

    def fresh(addr, data):
        if src[addr:addr+len(data)] != b'\xff'*len(data):
            raise ValueError(f'Busy patch reservation at {addr:#x}')
        out[addr:addr+len(data)] = data

    widths = (16, 14, 16, 16, 10)
    if tuple(src[W+c] for c in (0x103,0x19,0xf9,0xfa,0xc6)) != widths:
        raise ValueError('Unexpected original ticker width.')
    row = []
    for alias, c in enumerate(LABEL, 0x3f4):
        donor = 0x2f0 if c=='!' else 0xa4+ord(c)-65 if c.isupper() else 0x2d5+ord(c)-97
        descriptor = src[D+20*donor:D+20*(donor+1)]
        if descriptor[:12].hex() != '080008000000004000000000':
            raise ValueError('Unexpected glyph descriptor.')
        edge = 0
        for q, tile in enumerate(unpack_from('<4H', descriptor, 12)):
            start = G+2+32*tile
            if start+32 > D:
                raise ValueError('Glyph tile crosses the font table.')
            for j, pixels in enumerate(src[start:start+32]):
                x = 2*(j%4)+8*(q%2)
                if pixels&15: edge=max(edge,x+1)
                if pixels>>4: edge=max(edge,x+2)
        fresh(D+20*alias, descriptor)
        out[W+alias] = min(edge+1,16)
        row.append(alias)
    if sum(out[W+c] for c in row) > sum(widths):
        raise ValueError('Poison caption exceeds its original ticker width.')
    fresh(TEXT, pack('<8H',*row,0xffff))
    pack_into('<I',out,REF,ROM+TEXT)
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
