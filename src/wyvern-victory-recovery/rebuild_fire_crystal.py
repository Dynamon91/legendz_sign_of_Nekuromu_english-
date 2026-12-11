#!/usr/bin/env python3
"""Localize Fire Crystal in the native battle reward ticker."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from

BASE="417482c0e39595762b6e5355672da914f5616cf85afaf6516167e01b5cdbe1ea"
GBA=0x08000000
ENTRY,PRIOR=0x108d04,0x09e99811
HOOK,RECORD,ITEM_NAME=0x1e99870,0x1e99890,0x1e96c00
D,G,W=0x1731000,0x1720000,0x2cff42
ITEM="Fire Crystal"
STOCK_ITEM=(108,25,13,2,12,80,3,0xffff)

def build(src):
    if sha256(src).hexdigest()!=BASE:
        raise ValueError("Expected the pinned Ward Stone/Wyvern approach candidate.")
    if [unpack_from('<I',src,p)[0] for p in (0xfc81d4,0xfc81d8,0xfc81e0)]!=[GBA+D,GBA+G,GBA+W]:
        raise ValueError("Unexpected battle font tables.")
    out=bytearray(src)
    trans={}
    width={}
    for i,c in enumerate(sorted(set(ITEM)),0x3e0):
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
    def reserve(p, data):
        if src[p:p+len(data)]!=b'\xff'*len(data):
            raise ValueError(f"Reservation at {p:#x} is occupied.")
        out[p:p+len(data)]=data

    def encode(label, head=()):
        values=head+tuple(trans[c] for c in label)+(0xffff,)
        return pack(f'<{len(values)}H',*values)

    if sum(width[c] for c in ITEM)>145:
        raise ValueError("Battle caption is too wide.")
    original,pointer=0x151d244,0x1da758
    if unpack_from('<I',src,original)!=(GBA+pointer,) or unpack_from('<8H',src,pointer)!=STOCK_ITEM:
        raise ValueError("Unexpected Fire Crystal item record.")
    if unpack_from('<I',src,ENTRY)!=(PRIOR,):
        raise ValueError("Unexpected previous item lookup.")
    reserve(ITEM_NAME,encode(ITEM))
    reserve(RECORD,pack('<I',GBA+ITEM_NAME)+src[original+4:original+20])
    # Match item 29 and the stock Found ticker context; other lookups
    # tail-call the complete previous chain without altering the reward.
    body=(0x281d,0xd105,0x4641,0x4a03,0x4291,0xd101,0x4802,0x4770,0x4b02,0x4718)
    reserve(HOOK,pack('<10HIII',*body,0x083371ba,GBA+RECORD,PRIOR))
    pack_into('<I',out,ENTRY,GBA+HOOK+1)
    return bytes(out)

if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
