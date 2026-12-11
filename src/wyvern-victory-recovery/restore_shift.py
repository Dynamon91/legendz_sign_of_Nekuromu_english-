#!/usr/bin/env python3
"""Restore the seven native Shift Element announcements."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

BASE="b938a5a1ff50973228603e7e8b777826e5fca2af1ebe7aecb8cc42437499ee08"
GBA=0x08000000
REF,ROW=0xfc94e4,0x336abe
TEXT=0x1e96b00
D,G,W=0x1731000,0x1720000,0x2cff42
ELEMENTS=("Fire","Wind","Water","Earth","Light","Dark","Neutral")
LABELS=tuple(f"{e} shift!" for e in ELEMENTS)
SUFFIX=(0x19,0x5d,0x6d,0x65,0x55,0x7b,0x73,0x7f,0x65,0xc6,0xffff)

def build(src):
    if sha256(src).hexdigest()!=BASE:
        raise ValueError("Expected the pinned Ward Stone/Wyvern approach candidate.")
    if [unpack_from('<I',src,p)[0] for p in (0xfc81d4,0xfc81d8,0xfc81e0)]!=[GBA+D,GBA+G,GBA+W]:
        raise ValueError("Unexpected battle font tables.")
    out=bytearray(src)
    trans={}
    width={}
    for i,c in enumerate(sorted(set("".join(LABELS))),0x3b0):
        donor={' ':0,'!':0x2f0}.get(c,0xa4+ord(c)-65 if c.isupper() else 0x2d5+ord(c)-97)
        at=D+20*i
        desc=src[D+20*donor:D+20*(donor+1)]
        if src[at:at+20]!=b'\xff'*20 or desc[:12].hex()!='080008000000004000000000':
            raise ValueError("Occupied glyph reservation or invalid donor.")
        right=0
        for q,j in enumerate(unpack_from('<4H',desc,12)):
            start=G+2+32*j
            if start+32>D:
                raise ValueError("Donor tile outside battle font bank.")
            for p,b in enumerate(src[start:start+32]):
                if b&15: right=max(right,(p%4)*2+8*(q%2)+1)
                if b>>4: right=max(right,(p%4)*2+8*(q%2)+2)
        width[c]=4 if c==' ' else min(right+1,16)
        trans[c]=i
        out[W+i]=width[c]
        out[at:at+20]=desc
    pos=TEXT
    for i,label in enumerate(LABELS):
        ref,row=REF+i*4,ROW+i*24
        expected=((0x11f+i if i<6 else 0x132),)+SUFFIX
        if unpack_from('<I',src,ref)!=(GBA+row,) or unpack_from('<12H',src,row)!=expected:
            raise ValueError(f"Unexpected {ELEMENTS[i]} Shift Element record.")
        if sum(width[c] for c in label)>135:
            raise ValueError("Oversize Shift Element caption.")
        n=(len(label)+1)*2
        if src[pos:pos+n]!=b'\xff'*n:
            raise ValueError(f"String reservation at {pos:#x} is occupied.")
        pack_into(f'<{len(label)+1}H',out,pos,*(trans[c] for c in label),0xffff)
        pack_into('<I',out,ref,GBA+pos)
        pos+=n
    return bytes(out)

if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
