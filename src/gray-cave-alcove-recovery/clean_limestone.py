#!/usr/bin/env python3
"""Hide Limestone Cave's duplicate Japanese battle subtitle only."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import unpack_from, pack_into
BASE='2e85bb621027e78be04b33bd75b58c89a171e4a3e75b925c7881d301873cd8ec'
REF=0xfc9a58
EN, SUB, PAL, TILES=0x3454be,0x345578,0x3455d6,0x3455f8
HEADER=(48,42,16384,32768,0,0,0,16416,8,0,32768,48,12,0,16400,16384,14,0,16400,32,18,0,16,48,20,0)
OLD=(39,40,41,42,46,47,48,49,43,44,50,51,45,52,53,54,55,56,57,58,59)
BLANK=13

def build(source):
    if sha256(source).hexdigest()!=BASE:
        raise ValueError('Expected the verified Gray Cave Stone Cure candidate.')
    assert unpack_from('<4I',source,REF)==tuple(0x08000000+x for x in (EN,SUB,PAL,TILES))
    assert unpack_from('<47H',source,SUB)==HEADER+OLD
    assert PAL-SUB==2*(len(HEADER)+len(OLD))
    p=TILES+2+BLANK*32
    assert source[p:p+32]==bytes(32)
    result=bytearray(source)
    pack_into('<21H',result,SUB+2*len(HEADER),*([BLANK]*21))
    return bytes(result)

if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
