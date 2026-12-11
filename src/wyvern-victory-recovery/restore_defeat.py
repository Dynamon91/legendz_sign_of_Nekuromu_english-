#!/usr/bin/env python3
"""Translate the native defeat ticker, leaving battle and return logic alone."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

BASE="6da7414f14ebf9a425143e20f1fb96e65bb86cf908a6cab2d7fc6d6ba05af50b"
GBA=0x08000000
REF,ROW=0xfc9560,0x336cfa
D,G,W=0x1731000,0x1720000,0x2cff42
TXT="You lost..."
STOCK=(0x90,0x65,0x7a,0x16,0x24,0x40,0x2a,0x10,0xd3,0xd3,0xd3,0xffff)

def build(src):
    if sha256(src).hexdigest()!=BASE:
        raise ValueError("Expected the pinned Ward Stone/Wyvern approach candidate.")
    if unpack_from('<I',src,REF)!=(GBA+ROW,) or unpack_from('<12H',src,ROW)!=STOCK:
        raise ValueError("Unexpected stock defeat string.")
    if [unpack_from('<I',src,p)[0] for p in (0xfc81d4,0xfc81d8,0xfc81e0)]!=[GBA+D,GBA+G,GBA+W]:
        raise ValueError("Unexpected battle font tables.")
    out=bytearray(src)
    trans={}
    width={}
    for i,c in enumerate(sorted(set(TXT)),0x3a0):
        donor={' ':0,'.':0x2f2,'Y':0xbc}.get(c,0x2d5+ord(c)-97)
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
    if sum(width[c] for c in TXT)>130:
        raise ValueError("Defeat label too wide.")
    pack_into('<12H',out,ROW,*(trans[c] for c in TXT),0xffff)
    return bytes(out)

if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
