#!/usr/bin/env python3
"""Remove only the duplicate Japanese Volcano battle subheading."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import unpack_from,pack_into
BASE='84ec3decaf356ec6f1d65d9137cbbb1740f72a312fc6200d2410934b29280735'
ENTRY=0xfc98e8
EN,JP,PAL,TILES=0x33b436,0x33b4c8,0x33b510,0x33b532
HEADER=(32,36,16384,32768,0,0,0,16416,8,0,16400,16384,12,0,16400,32,16,0)
OLD=(6,31,32,33,35,36,37,38,34,6,39,40,41,42,43,44,45,6)
BLANK=6
def build(src):
    if sha256(src).hexdigest()!=BASE: raise ValueError('Expected the verified Fire Den route build.')
    if unpack_from('<4I',src,ENTRY)!=tuple(0x08000000+k for k in (EN,JP,PAL,TILES)):
        raise ValueError('Unexpected battle artwork references.')
    if JP+2*(len(HEADER)+len(OLD))!=PAL or unpack_from('<36H',src,JP)!=HEADER+OLD:
        raise ValueError('Unexpected Volcano Japanese subtitle map.')
    at=TILES+2+BLANK*32
    if src[at:at+32]!=bytes(32): raise ValueError('Replacement tile is not blank.')
    out=bytearray(src)
    pack_into('<18H',out,JP+2*len(HEADER),*([BLANK]*18))
    return out
if __name__=='__main__':
    p=ArgumentParser(description=__doc__);p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
