#!/usr/bin/env python3
"""Restore the ten missing elemental battle captions on the recovery build."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from

BASE = "f8c30ed9a4bcd791dcf4b6904d4585c403f43490d8564227a1c27e5405d81c8d"
ROM = 0x08000000
D, G, W = 0x1731000, 0x1720000, 0x2cff42
TEXT = 0x1e96700
ELEMENTS = ("Fire", "Wind", "Water", "Earth", "Light", "Dark")

def build(src):
    if sha256(src).hexdigest() != BASE:
        raise ValueError("Expected the verified Ward Stone recovery build.")
    if [unpack_from('<I', src, p)[0] for p in (0xfc81d4,0xfc81d8,0xfc81e0)] != [ROM+D,ROM+G,ROM+W]:
        raise ValueError("Unexpected battle font tables.")
    dst = bytearray(src)

    def allocate(p, data):
        if src[p:p+len(data)] != b'\xff'*len(data):
            raise ValueError(f"Reservation at {p:#x} is occupied.")
        dst[p:p+len(data)] = data

    labels = [(i,j,name+' follow-up'+'!'*(j+1)) for i,name in enumerate(ELEMENTS)
              if i != 1 for j in (0,1)]
    aliases, widths = {}, {}
    for alias,c in enumerate(sorted(set(''.join(label for _,_,label in labels))),0x380):
        donor = {' ':0,'!':0x2f0,'-':0x2f5}.get(c)
        if donor is None:
            donor = (0xa4+ord(c)-65) if c.isupper() else (0x2d5+ord(c)-97)
        descriptor = src[D+20*donor:D+20*(donor+1)]
        if descriptor[:12].hex() != '080008000000004000000000':
            raise ValueError("Unexpected glyph donor.")
        right = 0
        for q,j in enumerate(unpack_from('<4H', descriptor,12)):
            start = G+2+32*j
            if start+32 > D:
                raise ValueError("Glyph donor exceeds tile bank.")
            for p,b in enumerate(src[start:start+32]):
                if b&15: right=max(right,(p%4)*2+8*(q%2)+1)
                if b>>4: right=max(right,(p%4)*2+8*(q%2)+2)
        width = 4 if c == ' ' else min(16,right+1)
        if not 1<=width<=16:
            raise ValueError("Unexpected advance.")
        allocate(D+20*alias,descriptor)
        dst[W+alias]=width
        aliases[c],widths[c]=alias,width

    pos=TEXT
    for i,j,label in labels:
        row=0x336b66+i*0x22+j*0x10
        ref=0xfc9500+(2*i+j)*4
        expected=(0x11f+i,0x19,0x139,0x13a,0xf9,0xfa,0xc6)+(0xc6,)*j+(0xffff,)
        if unpack_from('<I',src,ref)!=(ROM+row,) or unpack_from(f'<{len(expected)}H',src,row)!=expected:
            raise ValueError(f"Unexpected {ELEMENTS[i]} caption row.")
        if sum(widths[c] for c in label)>170:
            raise ValueError("Caption exceeds battle ticker width.")
        data=pack(f'<{len(label)+1}H',*(aliases[c] for c in label),0xffff)
        allocate(pos,data)
        pack_into('<I',dst,ref,ROM+pos)
        pos+=len(data)
    return bytes(dst)

if __name__ == '__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
