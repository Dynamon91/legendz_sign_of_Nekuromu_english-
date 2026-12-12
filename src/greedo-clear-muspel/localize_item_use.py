#!/usr/bin/env python3
"""Localize the player's native generic battle item-use sentence."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from

BASE='bd48c415b81937141deb3cd41aab9a3bddb052610c3d86add8dc5a18756f6e77'
ROM=0x08000000
D,G,W=0x1731000,0x1720000,0x2cff42
REF,OLD,ROW=0xfc94c8,0x336a3e,0x1fbbd20
NATIVE=(0xffee,0x1a,0x133,0x134,0x2d,0x135,0x4d,0x10,0xc6,0xffff)


def build(source):
    if sha256(source).hexdigest()!=BASE:
        raise ValueError('Expected the verified Greedo HP recovery development ROM.')
    if tuple(unpack_from('<I',source,p)[0]-ROM for p in (0xfc81d4,0xfc81d8,0xfc81e0))!=(D,G,W):
        raise ValueError('Unexpected battle font tables.')
    if unpack_from('<I',source,REF)!=(ROM+OLD,) or unpack_from('<10H',source,OLD)!=NATIVE:
        raise ValueError('Unexpected native item-use sentence or actor token.')
    output=bytearray(source)

    def allocate(at,data):
        if source[at:at+len(data)] != b'\xff'*len(data):
            raise ValueError(f'Occupied reservation: {at:#x}')
        output[at:at+len(data)]=data

    label=' used an item!'
    aliases,widths={},{}
    for alias,c in enumerate(sorted(set(label)),0x304):
        donor={' ':0,'!':0x2f0}.get(c,0x2d5+ord(c)-97)
        desc=source[D+20*donor:D+20*(donor+1)]
        if desc[:12].hex()!='080008000000004000000000':
            raise ValueError(f'Unexpected glyph descriptor for {c!r}.')
        edge=0
        for q,j in enumerate(unpack_from('<4H',desc,12)):
            start=G+2+32*j
            if start+32>D:
                raise ValueError('Glyph tile crosses the font table.')
            for i,b in enumerate(source[start:start+32]):
                x=(i%4)*2+8*(q%2)
                if b&15: edge=max(edge,x+1)
                if b>>4: edge=max(edge,x+2)
        widths[c]=5 if c==' ' else min(edge+1,16)
        aliases[c]=alias
        allocate(D+20*alias,desc)
        output[W+alias]=widths[c]
    # The native actor variable stays at the front. Even the widest names
    # keep the localized suffix within the normal scrolling ticker budget.
    if sum(widths[c] for c in label)>140:
        raise ValueError('Actor suffix exceeds the ticker layout budget.')
    row=(0xffee,*(aliases[c] for c in label),0xffff)
    allocate(ROW,pack(f'<{len(row)}H',*row))
    pack_into('<I',output,REF,ROM+ROW)
    return bytes(output)


if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
