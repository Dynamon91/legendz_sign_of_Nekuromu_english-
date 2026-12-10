#!/usr/bin/env python3
"""Correct a temple nameplate and the verified local arrival headers."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack,pack_into,unpack_from

BASE='5a385e823bb1d874a75781ec67cf3712c8df291af7b4b03b9fa49f358bd65b78'
ROM=0x08000000
TABLE=0x18d1800
NEW_LABEL=0x1e97000
ROWS=((10,0x280aac,0x2803a2,0x280ab4),
      (11,0x280ad4,0x2803b0,0x280ae4))

def words(*v):
    return pack('<'+'H'*len(v),*v)

def stock_header(s):
    return words(*(0 if c==' ' else 0xa4+ord(c)-ord('A') for c in s),0xffff)

def build(src):
    if sha256(src).hexdigest()!=BASE:
        raise ValueError('Expected the verified Marinova ferry build.')
    d=bytearray(src)
    if unpack_from('<I',src,0xfc6e30)[0]!=ROM+0x1decaa:
        raise ValueError('Unexpected Mia nameplate pointer.')
    old=bytes.fromhex('390002000c002e0006002e0071005200ffff')
    if src[0x1decaa:0x1decaa+len(old)]!=old:
        raise ValueError('Unexpected source nameplate text.')
    # The portrait font already renders these mixed-case aliases for Leila.
    name=words(0xb0,0x2dd,0x2d5,0xffff)
    d[0x1decaa:0x1decaa+len(name)]=name
    if unpack_from('<I',src,0xbe030)[0]!=ROM+TABLE:
        raise ValueError('Unexpected arrivals table.')
    for row,jp,kana,en in ROWS:
        at=TABLE+row*12
        if unpack_from('<3I',src,at)!=(ROM+jp,ROM+kana,ROM+en) or src[en-2:en]!=b'\xff\xff':
            raise ValueError(f'Unexpected arrival row {row}.')
        pack_into('<I',d,at,ROM+en-2)
        if row==11:
            old=stock_header('ROCK CAVE')
            label=stock_header('ROCKWALL CAVE')
            if src[en:en+len(old)]!=old or src[NEW_LABEL:NEW_LABEL+len(label)]!=b'\xff'*len(label):
                raise ValueError('Unexpected cave header bytes.')
            d[NEW_LABEL:NEW_LABEL+len(label)]=label
            pack_into('<I',d,at+8,ROM+NEW_LABEL)
    return d

if __name__=='__main__':
    a=ArgumentParser(description=__doc__)
    a.add_argument('source',type=Path);a.add_argument('output',type=Path);p=a.parse_args()
    d=build(p.source.read_bytes())
    with p.output.open('xb') as f:f.write(d)
    print(sha256(d).hexdigest())
