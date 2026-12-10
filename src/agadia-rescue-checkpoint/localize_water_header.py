#!/usr/bin/env python3
"""Hide the Japanese duplicate in the existing English On the Water terrain banner."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack,unpack_from

BASE_HASH='34dcc56aa2ef159092de13b35a51c9917337a03c882282cab29e198150598607'
REF=0xfc9898
LO=0x339250
DATA=0x339298
BLANK=14
STOCK=(14,42,43,12,45,46,47,48,44,14,49,50,51,52,53,54,55,56)


def build(src, verify_hash=True):
    if verify_hash and sha256(src).hexdigest()!=BASE_HASH:
        raise ValueError('Expected the verified Agadia Road checkpoint.')
    if unpack_from('<4I',src,REF)!=(0x08339172,0x0833922c,0x08339274,0x08339296):
        raise ValueError('Unexpected On the Water terrain asset table row.')
    if src[0x33922c:0x339230]!=b'\x20\x00\x24\x00':
        raise ValueError('Unexpected subtitle OBJ layout.')
    if unpack_from('<18H',src,LO)!=STOCK or src[DATA+32*BLANK:DATA+32*(BLANK+1)]!=bytes(32):
        raise ValueError('Missing expected Japanese tile indices or transparent tile.')
    out=bytearray(src)
    # This tile list belongs solely to the lower Japanese rendering pass.
    # Actual tiles 12 and 14 are shared with English; neither bitmap is edited.
    out[LO:LO+len(STOCK)*2]=pack('<18H',*([BLANK]*18))
    return out


if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args()
    buf=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(buf)
    print(sha256(buf).hexdigest())
