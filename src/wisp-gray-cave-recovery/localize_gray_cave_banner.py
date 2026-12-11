#!/usr/bin/env python3
"""Use the existing English Gray Cave arrival without its duplicate subtitle."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

BASE='cbceab35f077bc7d2088524ea6e9a1f8ecb0996dd29e6952414ef051217796d9'
GBA=0x08000000
REF=0x18d1800+18*12

def build(src):
    if sha256(src).hexdigest()!=BASE:
        raise ValueError('Expected the verified Wisp dialogue build.')
    if unpack_from('<I',src,0xbe030)!=(0x098d1800,):
        raise ValueError('Unexpected arrival table.')
    old=unpack_from('<3I',src,REF)
    label=tuple(0 if c==' ' else 0xa4+ord(c)-65 for c in 'GRAY CAVE')+(0xffff,)
    addr=old[2]-GBA
    if old!=(0x08280bf2,0x0828042c,0x08280c02) or unpack_from('<11H',src,addr-2)!=(0xffff,*label):
        raise ValueError('Unexpected Gray Cave display row.')
    out=bytearray(src)
    # Keep the existing English title, map reference, and all story logic.
    pack_into('<I',out,REF,old[2]-2)
    return bytes(out)

if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
