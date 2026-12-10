#!/usr/bin/env python3
"""Use the existing English Stone Cure name in the field pickup line."""
import argparse
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from

BASE = '0147b60fb38eb87e492f45f46d1f821e5adcbaed77a4ef29fff3c011e0c88a35'
ROM = 0x08000000
ENTRY, PRIOR = 0x108d04, 0x09e99851
HOOK, ROW, TEXT = 0x1e998b0, 0x1e998e0, 0x1e96960
STOCK, NATIVE = 0x151d12c, 0x1da202

def build(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError('Expected the verified Gray Cave development ROM.')
    if unpack_from('<I',source,ENTRY) != (PRIOR,):
        raise ValueError('Unexpected prior item lookup.')
    if unpack_from('<I',source,STOCK)!=(ROM+NATIVE,) or unpack_from('<7H',source,NATIVE)!=(0xe,7,6,0x15,5,0xc,0xffff):
        raise ValueError('Unexpected Stone Cure item record.')
    out = bytearray(source)
    def allocate(at,data):
        if source[at:at+len(data)] != b'\xff'*len(data):
            raise ValueError(f'Occupied reservation: {at:#x}')
        out[at:at+len(data)] = data
    label='Stone Cure'
    glyphs=[0 if c==' ' else 0xa4+ord(c)-65 if c.isupper() else 0x2d5+ord(c)-97 for c in label]
    allocate(TEXT,pack('<11H',*glyphs,0xffff))
    allocate(ROW,pack('<I',ROM+TEXT)+source[STOCK+4:STOCK+20])
    # Match item 15 and only the native field pickup script family in r8.
    # Battle loot and other item lookups proceed through the prior chain.
    body=(0x280f,0xd108,0x4641,0x4a05,0x4291,0xd304,0x4a04,
          0x4291,0xd201,0x4804,0x4770,0x4b04,0x4718,0x46c0)
    allocate(HOOK,pack('<14HIIII',*body,0x0821e394,0x0821ed1e,ROM+ROW,PRIOR))
    pack_into('<I',out,ENTRY,ROM+HOOK+1)
    return bytes(out)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
