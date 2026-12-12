#!/usr/bin/env python3
"""Translate the Nezad rental title, selection names, choices and status."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into,unpack_from
BASE='a0c3ef00f252ed5ec943411a834422359c54edc2c1e1c60ada191d9eb093ac60'
TARGET='976617773142cceb99f37ec692be2a6992313c4f361b5ca77589f38e726f7293'
def build(src):
    if sha256(src).hexdigest()!=BASE: raise ValueError('Wrong Nezad Woods build.')
    get=lambda off:unpack_from('<I',src,off)[0]
    out=bytearray(src)
    if get(0xd527c)!=0x083c9b20 or get(0xdc358)!=0x0973c000: raise ValueError('Unexpected roster table pointers.')
    for i in range(236):
        a,b=0x3c9b20+28*i,0x173c000+28*i
        if src[a+8:a+28]!=src[b+8:b+28]: raise ValueError(f'Roster metadata mismatch: {i}.')
    for ref,at,old,words in (
        (0xd5204,0x60d3ee,'7b007f0061007a008f00c1007a00ffff',(0xb5,0x2d9,0x2e2,0x2e8,0x2d5,0x2e0,0x2e7,0xffff)),
        (0xd5858,0x60d3fe,'d4007b007f0061007a00c400ffff',(0xd4,0xb5,0x2d9,0x2e2,0x2e8,0xc4,0xffff)),
        (0xd585c,0x60d40c,'d400240022002900ffff',(0xd4,0xb1,0x2e3,0,0xffff)),
        (0xd52d4,0x60d416,'7b007f0061007a0011004f000300ffff',(0xb5,0x2d9,0x2e2,0x2e8,0x2d9,0x2d8,0,0xffff)),
    ):
        if get(ref)!=0x08000000+at or src[at:at+2*len(words)]!=bytes.fromhex(old): raise ValueError(f'Unexpected record at {at:#x}.')
        pack_into(f'<{len(words)}H',out,at,*words)
    pack_into('<I',out,0xd527c,0x0973c000)
    if sha256(out).hexdigest()!=TARGET: raise ValueError('Unexpected output.')
    return out
if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
