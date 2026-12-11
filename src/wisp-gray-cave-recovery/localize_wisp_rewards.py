#!/usr/bin/env python3
"""Localize the native new-move ticker and the battle-only Magic Stone label."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from

BASE = "310c4295247fd97da966521374b78cd5c979a993eedfa63382203118ca73f5e0"
ROM = 0x08000000
D, G, W = 0x1731000, 0x1720000, 0x2cff42
ENTRY, PRIOR = 0x108d04, 0x09e99871
HOOK, RECORD = 0x1e998b0, 0x1e998d0
REWARD, MOVE = 0x1e96cc0, 0x1e96ce0
REWARD_ROW, MOVE_REF, MOVE_ROW = 0x151d2f8, 0xfc965c, 0x3371a2

def build(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError("Expected the pinned Ancient City recovery ROM.")
    assert [unpack_from('<I',source,p)[0] for p in (0xfc81d4,0xfc81d8,0xfc81e0)] == [ROM+D,ROM+G,ROM+W]
    assert unpack_from('<I',source,ENTRY) == (PRIOR,)
    assert unpack_from('<I',source,MOVE_REF) == (ROM+MOVE_ROW,)
    assert source[MOVE_ROW:MOVE_ROW+24].hex() == '1b010c0002000a012d001b002700220002001000c600ffff'
    assert unpack_from('<I',source,REWARD_ROW) == (ROM+0x1daa90,)
    assert source[0x1daa90:0x1daaa0].hex() == '1f00280050000800190002000c00ffff'
    out = bytearray(source)
    def allocate(p,data):
        if source[p:p+len(data)] != b'\xff'*len(data):
            raise ValueError(f'Occupied reservation: {p:#x}')
        out[p:p+len(data)] = data

    labels = ('Magic Stone','New move!')
    glyphs, widths = {}, {}
    for i,c in enumerate(sorted(set(''.join(labels))),0x3c6):
        donor={' ':0,'!':0x2f0}.get(c,0xa4+ord(c)-65 if c.isupper() else 0x2d5+ord(c)-97)
        desc=source[D+20*donor:D+20*(donor+1)]
        assert desc[:12].hex() == '080008000000004000000000'
        right=0
        for q,j in enumerate(unpack_from('<4H',desc,12)):
            start=G+2+32*j
            assert start+32 <= D
            for p,b in enumerate(source[start:start+32]):
                if b&15: right=max(right,(p%4)*2+8*(q%2)+1)
                if b>>4: right=max(right,(p%4)*2+8*(q%2)+2)
        widths[c]=4 if c==' ' else min(right+1,16)
        glyphs[c]=i
        allocate(D+20*i,desc)
        out[W+i]=widths[c]

    for text,where,limit in zip(labels,(REWARD,MOVE),(124,148)):
        assert sum(widths[c] for c in text) <= limit
        allocate(where,pack(f'<{len(text)+1}H',*(glyphs[c] for c in text),0xffff))
    allocate(RECORD,pack('<I',ROM+REWARD)+source[REWARD_ROW+4:REWARD_ROW+20])
    # Match item 38 solely for the native Found caller and preserve the
    # previous lookup chain for every other item and context.
    body=(0x2826,0xd105,0x4641,0x4a03,0x4291,0xd101,0x4802,0x4770,0x4b02,0x4718)
    allocate(HOOK,pack('<10HIII',*body,0x083371ba,ROM+RECORD,PRIOR))
    pack_into('<I',out,ENTRY,ROM+HOOK+1)
    pack_into('<I',out,MOVE_REF,ROM+MOVE)
    return bytes(out)

if __name__ == '__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
