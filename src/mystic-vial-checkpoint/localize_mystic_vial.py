#!/usr/bin/env python3
"""Use Mystic Vial in the field pickup line without changing the item."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack,pack_into,unpack_from

BASE='1b31a567c42d9e4cab150e8c5372598c35f6b916fc5a037c1512ccef068a06af'
ROM=0x08000000
ENTRY=0x108d04
OLD=0x09e99641
HOOK,ROW,TEXT=0x1e99700,0x1e99730,0x1e96680

def build(source):
    if sha256(source).hexdigest()!=BASE:
        raise ValueError('Expected the verified Dwarf’s Mine arrival build.')
    out=bytearray(source)

    def allocate(at,data):
        if source[at:at+len(data)]!=b'\xff'*len(data):
            raise ValueError(f'Unexpected nonempty reservation at {at:#x}.')
        out[at:at+len(data)]=data

    original=0x151d064
    if unpack_from('<I',source,original)!=(ROM+0x1d9dc6,) or unpack_from('<9H',source,0x1d9dc6)!=(0xc,0x2e,0xd,2,0x19,0xa,0x3f,0x2e,0xffff):
        raise ValueError('Unexpected Mystic Vial stock record.')
    label='Mystic Vial'
    chars=tuple(0 if c==' ' else 0xa4+ord(c)-65 if c.isupper() else 0x2d5+ord(c)-97 for c in label)
    allocate(TEXT,pack('<12H',*chars,0xffff))
    allocate(ROW,pack('<I',ROM+TEXT)+source[original+4:original+20])
    # Match item 5 and the native field pickup script family in r8.
    # Return the display-only copy or tail-call the existing item lookup.
    body=(0x2805,0xd108,0x4641,0x4a05,0x4291,0xd304,0x4a04,
          0x4291,0xd201,0x4804,0x4770,0x4b04,0x4718,0x46c0)
    allocate(HOOK,pack('<14HIIII',*body,0x0821e394,0x0821ed1e,ROM+ROW,OLD))
    if unpack_from('<I',source,ENTRY)!=(OLD,):
        raise ValueError('Unexpected previous item lookup.')
    pack_into('<I',out,ENTRY,ROM+HOOK+1)
    return bytes(out)

if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
