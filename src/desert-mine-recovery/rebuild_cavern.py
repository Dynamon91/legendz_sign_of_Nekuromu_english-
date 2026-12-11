#!/usr/bin/env python3
"""Localize the Desert Path Element Orb chest, without altering loot."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack,pack_into,unpack_from

BASE='b7f57d7b2a05750c2de91c35f0f8afa0bf8e3dc19affb8aa861fbfd7d8ae3792'
ROM=0x08000000
ENTRY=0x108d04
OLD=0x09e99681
HOOK=0x1e996c0
ROW=0x1e99700
TEXT=0x1e96680

def build(source):
    if sha256(source).hexdigest()!=BASE:
        raise ValueError('Expected the verified Desert Path development ROM.')
    out=bytearray(source)

    def check(ok,what):
        if not ok:
            raise ValueError('Unexpected '+what)
    def allocate(at,data):
        check(source[at:at+len(data)]==b'\xff'*len(data),
              f'nonempty reservation at {at:#x}')
        out[at:at+len(data)]=data

    # In the standard field pickup script family, item 12 is an Element Orb.
    # Return a display-only record. Every other caller reaches the old chain.
    original=0x151d0f0
    check(unpack_from('<I',source,original)==(ROM+0x1da0c4,) and
          unpack_from('<8H',source,0x1da0c4)==(0x38,8,0xe,2,0x19,0x10,0x1f,0xffff),
          'Element Orb stock record')
    label='Element Orb'
    chars=tuple(0 if c==' ' else 0xa4+ord(c)-65 if c.isupper() else 0x2d5+ord(c)-97 for c in label)
    allocate(TEXT,pack('<12H',*chars,0xffff))
    allocate(ROW,pack('<I',ROM+TEXT)+source[original+4:original+20])
    # cmp r0,#12; bne fallback; mov r1,r8; compare pickup script range;
    # if matching, return clone row; else tail-call existing lookup.
    # Halfwords 3/6/9/11 reference literals at offsets 28/32/36/40.
    body=(0x280c,0xd108,0x4641,0x4a05,0x4291,0xd304,0x4a04,
          0x4291,0xd201,0x4804,0x4770,0x4b04,0x4718,0x46c0)
    allocate(HOOK,pack('<14HIIII',*body,0x0821e394,0x0821ed1e,ROM+ROW,OLD))
    check(unpack_from('<I',source,ENTRY)==(OLD,),'item lookup hook')
    pack_into('<I',out,ENTRY,ROM+HOOK+1)
    return bytes(out)

if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
