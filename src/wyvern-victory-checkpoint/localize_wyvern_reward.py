#!/usr/bin/env python3
"""Use the inventory name Magic Stone in the native battle Found ticker."""
import argparse
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from

BASE = '2678816c16cde9afb393b94866124e0e49b6aeaab34030738d35985fd843ca64'
ROM = 0x08000000
ENTRY, PRIOR = 0x108d04, 0x09e997d1
HOOK, ROW, TEXT = 0x1e99850, 0x1e99880, 0x1e96900
STOCK, NATIVE = 0x151d2f8, 0x1daa90

def build(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError('Expected the verified Wind Lea development ROM.')
    if unpack_from('<I',source,ENTRY) != (PRIOR,):
        raise ValueError('Unexpected prior item lookup.')
    if unpack_from('<I',source,STOCK)!=(ROM+NATIVE,) or unpack_from('<8H',source,NATIVE)!=(0x1f,0x28,0x50,8,0x19,2,0xc,0xffff):
        raise ValueError('Unexpected Magic Stone item.')
    out = bytearray(source)
    def allocate(at,data):
        if source[at:at+len(data)] != b'\xff'*len(data):
            raise ValueError(f'Occupied reservation: {at:#x}')
        out[at:at+len(data)] = data
    glyph = {c:i for i,c in enumerate(' !-DEFLSWacdefghiklnoprtuwTmsy',0x305)}
    glyph['M']=0xb0
    label='Magic Stone'
    allocate(TEXT,pack('<12H',*(glyph[c] for c in label),0xffff))
    allocate(ROW,pack('<I',ROM+TEXT)+source[STOCK+4:STOCK+20])
    # Select item 38 solely for the native Found caller. Everything else
    # reaches the existing chain with the original item and context.
    body=(0x2826,0xd105,0x4641,0x4a03,0x4291,0xd101,0x4802,0x4770,0x4b02,0x4718)
    allocate(HOOK,pack('<10HIII',*body,0x083371ba,ROM+ROW,PRIOR))
    pack_into('<I',out,ENTRY,ROM+HOOK+1)
    return bytes(out)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
