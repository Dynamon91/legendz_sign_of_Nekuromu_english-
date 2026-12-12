#!/usr/bin/env python3
"""Remove only the duplicate Japanese Forest battle subheading."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import unpack_from,pack_into
BASE='0076a4fb0daf7bd96c01e22cf29b3c2f21bb0843557e02a666467d1b4e65ac23'
ENTRY=0xfc9878
EN,JP,PAL,TILES=0x338658,0x3386de,0x338720,0x338742
HEADER=(32,30,16384,32768,0,0,32768,32,8,0,16400,16384,10,0,16,32,14,0)
OLD=(28,29,30,31,33,34,35,36,32,37,38,39,40,41,42)
BLANK=4
def build(src):
    if sha256(src).hexdigest()!=BASE: raise ValueError('Expected the verified Golem Forest route build.')
    if unpack_from('<4I',src,ENTRY)!=tuple(0x08000000+k for k in (EN,JP,PAL,TILES)):
        raise ValueError('Unexpected battle artwork references.')
    if JP+2*(len(HEADER)+len(OLD))!=PAL or unpack_from('<33H',src,JP)!=HEADER+OLD:
        raise ValueError('Unexpected Forest Japanese subtitle map.')
    at=TILES+2+BLANK*32
    if src[at:at+32]!=bytes(32): raise ValueError('Replacement tile is not blank.')
    out=bytearray(src)
    pack_into('<15H',out,JP+2*len(HEADER),*([BLANK]*15))
    return out
if __name__=='__main__':
    p=ArgumentParser(description=__doc__);p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
