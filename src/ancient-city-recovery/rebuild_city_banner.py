#!/usr/bin/env python3
"""Make the Ancient City arrival banner match the existing English map name."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from

BASE='f0dc19d40cfe2131dc41605a550383ffdcb04c06a2920f82d34492075a3dd0b6'
GBA=0x08000000
REF=0x18d1800+20*12
TEXT=0x1e96940

def glyphs(s):
    return [0 if c==' ' else 0xa4+ord(c)-65 for c in s]+[0xffff]

def build(src):
    if sha256(src).hexdigest()!=BASE:
        raise ValueError('Expected the verified Wyvern victory build.')
    if unpack_from('<I',src,0xbe030)!=(0x098d1800,):
        raise ValueError('Unexpected arrival table.')
    old=unpack_from('<3I',src,REF)
    if old!=(0x08280c46,0x08280458,0x08280c58) or unpack_from('<13H',src,old[2]-GBA)!=tuple(glyphs('ANCIENT TOWN')):
        raise ValueError('Unexpected Ancient Town record.')
    payload=pack('<14H',0xffff,*glyphs('ANCIENT CITY'))
    if src[TEXT:TEXT+len(payload)]!=b'\xff'*len(payload):
        raise ValueError('Occupied display reservation.')
    out=bytearray(src)
    out[TEXT:TEXT+len(payload)] = payload
    # Change only the two display columns; preserve the middle map-name
    # reference, all triggers, and the original arrival timing and artwork.
    pack_into('<3I',out,REF,GBA+TEXT,old[1],GBA+TEXT+2)
    return bytes(out)

if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
