#!/usr/bin/env python3
"""Use the existing English Warp Stone name in the field pickup line."""
import argparse
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from

BASE = '0ab529fb7ae537193470e55431c61622ac74f7599ffa957e8318bb31af4d3b96'
ROM = 0x08000000
ENTRY, PRIOR = 0x108d04, 0x09e99961
HOOK, ROW, TEXT = 0x1fbba00, 0x1fbba40, 0x1fbba80
STOCK, NATIVE = 0x151d3fc, 0x1daf76

def build(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError('Expected the verified Magic Stone development ROM.')
    if unpack_from('<I',source,ENTRY) != (PRIOR,):
        raise ValueError('Unexpected prior item lookup.')
    if unpack_from('<I',source,STOCK)!=(ROM+NATIVE,) or unpack_from('<7H',source,NATIVE)!=(0x13,0x2e,0xf,3,0xe,7,0xffff):
        raise ValueError('Unexpected Warp Stone item record.')
    out = bytearray(source)
    def allocate(at,data):
        if source[at:at+len(data)] != b'\xff'*len(data):
            raise ValueError(f'Occupied reservation: {at:#x}')
        out[at:at+len(data)] = data
    label='Warp Stone'
    glyphs=[0 if c==' ' else 0xa4+ord(c)-65 if c.isupper() else 0x2d5+ord(c)-97 for c in label]
    allocate(TEXT,pack('<11H',*glyphs,0xffff))
    allocate(ROW,pack('<I',ROM+TEXT)+source[STOCK+4:STOCK+20])
    # Match item 51 and only the native field pickup script family in r8.
    # Battle loot and other item lookups proceed through the prior chain.
    body=(0x2833,0xd108,0x4641,0x4a05,0x4291,0xd304,0x4a04,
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
