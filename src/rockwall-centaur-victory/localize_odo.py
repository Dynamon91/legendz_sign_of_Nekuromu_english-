#!/usr/bin/env python3
"""Use the existing portrait font for the verified Lighthouse speaker Odo."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack,pack_into,unpack_from

BASE='f42dcd07b9970a55a3de1597a7ae7a5ee536c9269b7f822726ace15040768fd7'
PTR=0xfc6e78
ADDR=0x1e96400
ROM=0x08000000

def build(source):
    if sha256(source).hexdigest()!=BASE:
        raise ValueError('Expected the verified combined battle build.')
    if unpack_from('<I',source,PTR)[0]!=ROM+0x1ded7c or source[0x1ded7c:0x1ded82]!=bytes.fromhex('56008f00ffff'):
        raise ValueError('Unexpected Odo nameplate pointer or source.')
    word=pack('<4H',0xb2,0x2d8,0x2e3,0xffff)
    if source[ADDR:ADDR+len(word)]!=b'\xff'*len(word):
        raise ValueError('Name storage is occupied.')
    data=bytearray(source)
    data[ADDR:ADDR+len(word)]=word
    pack_into('<I',data,PTR,ROM+ADDR)
    return data

if __name__=='__main__':
    a=ArgumentParser(description=__doc__)
    a.add_argument('source',type=Path);a.add_argument('output',type=Path);p=a.parse_args()
    d=build(p.source.read_bytes())
    with p.output.open('xb') as f:f.write(d)
    print(sha256(d).hexdigest())
