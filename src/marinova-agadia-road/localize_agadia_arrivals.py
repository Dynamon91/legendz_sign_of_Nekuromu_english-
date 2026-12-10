#!/usr/bin/env python3
"""Clean Rigor and Agadia arrivals and the temple messenger nameplate."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack,pack_into,unpack_from
BASE='9f7bd80029239e4548513f0cbdc1a2bb8f16d609c05c1934ffe098f69fce1f00'
ROM=0x08000000
TABLE=0x18d1800
NEW=0x1e96500
ROWS=((7,0x280a38,0x280372,0x280a44),(9,0x280a84,0x280390,0x280a94))
def header(s):
    return pack('<'+'H'*(len(s)+1),*(0 if c==' ' else 0xa4+ord(c)-65 for c in s),0xffff)
def build(src):
    if sha256(src).hexdigest()!=BASE:
        raise ValueError('Expected the verified item-help build.')
    if unpack_from('<I',src,0xbe030)[0]!=ROM+TABLE:
        raise ValueError('Unexpected arrival text table.')
    d=bytearray(src)
    for row,jp,kana,en in ROWS:
        at=TABLE+row*12
        if unpack_from('<3I',src,at)!=(ROM+jp,ROM+kana,ROM+en) or src[en-2:en]!=b'\xff\xff':
            raise ValueError(f'Unexpected labels in row {row}.')
        pack_into('<I',d,at,ROM+en-2)
        if row==9:
            old=header('AGADIA VILL')
            new=header('AGADIA VILLAGE')
            if src[en:en+len(old)]!=old or src[NEW:NEW+len(new)]!=b'\xff'*len(new):
                raise ValueError('Unexpected Agadia header bytes.')
            d[NEW:NEW+len(new)]=new
            pack_into('<I',d,at+8,ROM+NEW)
    # The temple messenger's Japanese speaker tag is a separate portrait label.
    ref,orig,addr=0xfc6e90,0x1dedbe,0x1e96530
    if unpack_from('<I',src,ref)[0]!=ROM+orig or src[orig:orig+16]!=bytes.fromhex('2a002e00270008002f0006002800ffff'):
        raise ValueError('Unexpected temple messenger label.')
    label='Messenger'
    codes=[0xa4+ord(c)-65 if c.isupper() else 0x2d5+ord(c)-97 for c in label]
    encoded=pack('<'+'H'*(len(codes)+1),*codes,0xffff)
    if src[addr:addr+len(encoded)]!=b'\xff'*len(encoded):
        raise ValueError('Messenger label space is occupied.')
    d[addr:addr+len(encoded)]=encoded
    pack_into('<I',d,ref,ROM+addr)
    return d

if __name__=='__main__':
    a=ArgumentParser(description=__doc__)
    a.add_argument('source',type=Path);a.add_argument('output',type=Path);p=a.parse_args()
    d=build(p.source.read_bytes())
    with p.output.open('xb') as f:f.write(d)
    print(sha256(d).hexdigest())
