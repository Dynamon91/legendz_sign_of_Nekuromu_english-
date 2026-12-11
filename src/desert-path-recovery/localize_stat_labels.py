#!/usr/bin/env python3
"""Translate the six remaining Japanese stat labels in the level-up ticker."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

BASE="fdc5b877dd429ff3f78e53dfb69d7260df698d517066bb6926edb8ae1dd292f1"
ROM=0x08000000
ROWS=((0x3374f4,(93,109,101,168),'Shift E'),
      (0x337508,(0x11,6,0x27),'Attack'),
      (0x33751a,(0x126,0x127,0x125),'Defense'),
      (0x33752c,(0x10d,0x125),'Magic'),
      (0x33753c,(0x10d,0x126,0x127),'M. Def.'),
      (0x33754e,(0xd,0x3e,0x24,0xb),'Speed'))
SUFFIX=(0,0xffe9,0xb8,0xb3,0xc6,0xffff)
TEXT=0x1fbc000

def build(source):
    if sha256(source).hexdigest()!=BASE:
        raise ValueError("Expected the verified recovered Desert Path build.")
    out=bytearray(source)
    d,g=(v-ROM for v in unpack_from('<2I',source,0xfc81d4))
    w=unpack_from('<I',source,0xfc81e0)[0]-ROM
    if (d,g,w)!=(0x1731000,0x1720000,0x2cff42):
        raise ValueError("Unexpected battle font tables.")
    aliases={};adv={}
    def write(at,data):
        if source[at:at+len(data)]!=b'\xff'*len(data):
            raise ValueError(f"Reservation at {at:#x} is occupied.")
        out[at:at+len(data)]=data
    for alias,c in enumerate(sorted(set(''.join(label for _,_,label in ROWS))),0x360):
        code=0 if c==' ' else 0x2f2 if c=='.' else 0xa4+ord(c)-65 if c.isupper() else 0x2d5+ord(c)-97
        descriptor=source[d+20*code:d+20*(code+1)]
        if descriptor[:12].hex()!='080008000000004000000000':
            raise ValueError("Unexpected donor descriptor.")
        right=0
        for q,j in enumerate(unpack_from('<4H',descriptor,12)):
            start=g+2+32*j
            if start+32>d:raise ValueError("Unexpected donor tile.")
            for pixel,v in enumerate(source[start:start+32]):
                if v&15:right=max(right,(pixel%4)*2+8*(q%2)+1)
                if v>>4:right=max(right,(pixel%4)*2+8*(q%2)+2)
        width=4 if c==' ' else min(right+1,16)
        if not 1<=width<=16:
            raise ValueError("Unsafe ticker glyph advance.")
        write(d+20*alias,descriptor)
        out[w+alias]=width
        aliases[c]=alias;adv[c]=width
    from struct import pack
    cursor=TEXT
    for i,(row,original,title) in enumerate(ROWS):
        ref=0xfc9740+4*i
        expected=original+SUFFIX
        if unpack_from('<I',source,ref)!=(ROM+row,) or unpack_from(f'<{len(expected)}H',source,row)!=expected:
            raise ValueError("Unexpected native level-up caption.")
        if sum(adv[c] for c in title)>84:
            raise ValueError("Level-up label is too wide.")
        words=tuple(aliases[c] for c in title)+SUFFIX
        blob=pack(f'<{len(words)}H',*words)
        write(cursor,blob)
        pack_into('<I',out,ref,ROM+cursor)
        cursor+=len(blob)
    return bytes(out)

if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path);p.add_argument("output",type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open("xb") as f:f.write(patched)
    print(sha256(patched).hexdigest())
