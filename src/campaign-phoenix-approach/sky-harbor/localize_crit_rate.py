#!/usr/bin/env python3
"""Translate the native in-battle Crit Stone confirmation, not the item effect."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from

BASE = '34b331af19ba4601eee32d8486909ee666b307e0ecc73d1135aa590e39bc4a57'
ROM = 0x08000000
D, G, W = 0x1731000, 0x1720000, 0x2cff42
REF, OLD, ROW = 0xfc97b0, 0x337710, 0x1fbbda0
OLD_CODES = (0x59, 0x79, 0x64, 0x9b, 0x57, 0x7a, 0x12b, 0xb8, 0xb3, 0xc6, 0xffff)
LABEL = 'Crit up!'
SLOTS = range(0x3d6, 0x3de)

def build(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError('Expected the pinned Fire Trial development build.')
    if tuple(unpack_from('<I', source, p)[0]-ROM for p in (0xfc81d4,0xfc81d8,0xfc81e0)) != (D,G,W):
        raise ValueError('Unexpected battle font tables.')
    if source[REF:REF+4] != pack('<I', ROM+OLD) or source[OLD:OLD+22] != pack('<11H', *OLD_CODES):
        raise ValueError('Unexpected native Crit Stone notice.')
    out = bytearray(source)
    aliases = {}
    widths = {}
    for c, code in zip(sorted(set(LABEL)), SLOTS, strict=True):
        donor = 0 if c==' ' else 0x2f0 if c=='!' else 0xa4+ord(c)-65 if c.isupper() else 0x2d5+ord(c)-97
        desc = source[D+donor*20:D+(donor+1)*20]
        if desc[:12].hex() != '080008000000004000000000':
            raise ValueError(f'Unexpected battle font glyph for {c!r}.')
        edge=0
        for quadrant,tile in enumerate(unpack_from('<4H',desc,12)):
            start=G+2+tile*32
            if start+32 > D:
                raise ValueError('Glyph tile crosses the font table.')
            for i,b in enumerate(source[start:start+32]):
                x=(i%4)*2+8*(quadrant%2)
                if b&15: edge=max(edge,x+1)
                if b>>4: edge=max(edge,x+2)
        assert (c==' ' and edge==0) or (2<=edge<=16)
        width = 5 if c==' ' else min(edge+1,16)
        at=D+20*code
        if source[at:at+20] != b'\xff'*20:
            raise ValueError(f'Glyph reservation occupied: {code:#x}')
        out[at:at+20]=desc
        out[W+code]=width
        aliases[c]=code
        widths[c]=width
    text = LABEL + " "  # right-aligned ticker needs a native-width margin
    width=sum(widths[c] for c in text)
    if width>sum(source[W+j] for j in OLD_CODES[:-1]):
        raise ValueError('English is wider than native space.')
    row=pack(f'<{len(text)+1}H', *(aliases[c] for c in text), 0xffff)
    if source[ROW:ROW+len(row)] != b'\xff'*len(row):
        raise ValueError('Notice reservation occupied.')
    out[ROW:ROW+len(row)]=row
    pack_into('<I',out,REF,ROM+ROW)
    print(f'{LABEL} {width}px, fits original width')
    return out

if __name__ == '__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:
        f.write(patched)
    print(sha256(patched).hexdigest())
