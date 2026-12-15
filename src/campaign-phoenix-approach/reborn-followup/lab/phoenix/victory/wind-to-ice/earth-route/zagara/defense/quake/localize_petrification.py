#!/usr/bin/env python3
"""Translate native ongoing petrification and Stone Cure battle captions."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from

BASE = '3790568d5ed8c6ae8e3c31db24451a2c663ec88e2a38d8dd5ed670159d990653'
ROM, DESC, GRAPHICS, WIDTH = 0x08000000, 0x1731000, 0x1720000, 0x2cff42
FREE = 0x1000F80
STATUS = (26,262,263,12,19,2,41,198,0xffff)
CURE = (25,262,263,47,255,9,16,198,0xffff)
ROWS = [
    (0xfc94dc,0x336a9a,0xffec,STATUS,' is petrified!'),
    (0xfc9590,0x336dda,0xffec,STATUS,' is petrified!'),
    (0xfc9594,0x336dee,0xffeb,STATUS,' is petrified!'),
    (0xfc9620,0x337064,0xffec,STATUS,' is petrified!'),
    (0xfc978c,0x33764c,0xffeb,STATUS,' is petrified!'),
    (0xfc9624,0x337078,0xffec,CURE,' can move!'),
    (0xfc9790,0x337660,0xffeb,CURE,' can move!'),
]

def build(src):
    if sha256(src).hexdigest() != BASE:
        raise ValueError('Expected exact pinned BLVJ campaign lab build.')
    if tuple(unpack_from('<I', src, p)[0]-ROM for p in (0xfc81d4,0xfc81d8,0xfc81e0)) != (DESC,GRAPHICS,WIDTH):
        raise ValueError('Unknown battle font.')
    dst = bytearray(src)

    def allocate(p, data):
        if dst[p:p+len(data)] != b'\xff'*len(data):
            raise ValueError(f'Occupied reservation: {p:#x}')
        dst[p:p+len(data)] = data

    labels = sorted({row[4] for row in ROWS})
    glyphs = dict(zip(sorted(set(''.join(labels))), [*range(0x396,0x3a0),*range(0x374,0x380)]))
    for c, code in glyphs.items():
        donor = {' ':0,'!':0x2f0}.get(c,0x2d5+ord(c)-97)
        descriptor = src[DESC+20*donor:DESC+20*(donor+1)]
        if descriptor[:12].hex() != '080008000000004000000000':
            raise ValueError('Unknown glyph descriptor')
        right = 0
        for q, tile in enumerate(unpack_from('<4H',descriptor,12)):
            start = GRAPHICS+2+32*tile
            if start+32 > DESC:
                raise ValueError('Glyph tile outside graphics bank')
            for j, pixels in enumerate(src[start:start+32]):
                x = 2*(j%4)+8*(q%2)
                if pixels&15: right=max(right,x+1)
                if pixels>>4: right=max(right,x+2)
        allocate(DESC+20*code,descriptor)
        dst[WIDTH+code] = 4 if c == ' ' else min(right+1,16)

    pos = FREE
    cache = {}
    for ref, row, actor, old, label in ROWS:
        if unpack_from('<I',src,ref) != (ROM+row,) or src[row:row+2*(len(old)+1)] != pack(f'<{len(old)+1}H',actor,*old):
            raise ValueError(f'Unknown native actor/caption at {ref:#x}')
        new = [glyphs[c] for c in label]
        if sum(dst[WIDTH+c] for c in new) > 117:
            raise ValueError(f'Translated caption exceeds 117-pixel suffix budget: {label}')
        if (actor,label) not in cache:
            data = pack(f'<{len(new)+2}H',actor,*new,0xffff)
            allocate(pos,data)
            cache[actor,label] = pos
            pos += len(data)
        pack_into('<I',dst,ref,ROM+cache[actor,label])
    return bytes(dst)

if __name__ == '__main__':
    p = ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('output',type=Path)
    a = p.parse_args()
    patched = build(a.source.read_bytes())
    with a.output.open('xb') as f:
        f.write(patched)
    print(sha256(patched).hexdigest())
