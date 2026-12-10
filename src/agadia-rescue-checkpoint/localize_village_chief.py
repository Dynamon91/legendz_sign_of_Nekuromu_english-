#!/usr/bin/env python3
"""Localize the confirmed village chief nameplate without modifying dialogue."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack,unpack_from
BASE='7451a9fcfdcff605662c8142130f3bf0ff67f733e51f6b8a41b17042466a68de'
ROM=0x08000000
REF=0xfc6e98
NAME=0x1dedd6
def build(src):
    if sha256(src).hexdigest()!=BASE:
        raise ValueError('Expected the verified combined stat and water build.')
    if unpack_from('<I',src,REF)[0]!=ROM+NAME or src[NAME:NAME+12]!=bytes.fromhex('0f002e00110050000300ffff'):
        raise ValueError('Unexpected village chief nameplate source.')
    d=bytearray(src)
    # "Chief" is five glyphs, identical to the native record width.
    d[NAME:NAME+12]=pack('<6H',0xa6,0x2dc,0x2dd,0x2d9,0x2da,0xffff)
    return d

if __name__=='__main__':
    a=ArgumentParser(description=__doc__)
    a.add_argument('source',type=Path);a.add_argument('output',type=Path);p=a.parse_args()
    d=build(p.source.read_bytes())
    with p.output.open('xb') as f:f.write(d)
    print(sha256(d).hexdigest())
