#!/usr/bin/env python3
"""Translate the Magic Stone and MP Essence in the native field pickup formatter."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from

BASE = '3790568d5ed8c6ae8e3c31db24451a2c663ec88e2a38d8dd5ed670159d990653'
ROM = 0x08000000
ENTRY, PRIOR = 0x108d04, 0x09e9a281
FIELDS = (0x0821e394, 0x0821ed1e)
ITEMS = (
    (38, 0x1daa90, (31,40,80,8,25,2,12,0xffff), 'Magic Stone', 0x1e9aa00),
    (50, 0x1daf1c, (0xb0,0xb3,25,35,20,0xffff), 'MP Essence', 0x1e9aa80),
)

def build(src):
    if sha256(src).hexdigest() != BASE or unpack_from('<I',src,ENTRY) != (PRIOR,):
        raise ValueError('Expected the exact pinned development ROM.')
    out=bytearray(src)
    def fresh(addr,data):
        if src[addr:addr+len(data)] != b'\xff'*len(data):
            raise ValueError(f'Occupied reservation: {addr:#x}')
        out[addr:addr+len(data)]=data
    follow=PRIOR
    for item,native,stock,label,hook in reversed(ITEMS):
        row,text=hook+0x40,hook+0x60
        original=0x151d000+item*20
        if unpack_from('<I',src,original)!=(ROM+native,) or src[native:native+2*len(stock)]!=pack('<'+'H'*len(stock),*stock):
            raise ValueError(f'Unexpected native item {item} record.')
        words=[0 if c==' ' else 0xa4+ord(c)-65 if c.isupper() else 0x2d5+ord(c)-97 for c in label]
        fresh(text,pack('<'+'H'*(len(words)+1),*words,0xffff))
        fresh(row,pack('<I',ROM+text)+src[original+4:original+20])
        # Return the English row only for this ID and the original field stream.
        body=(0x2800|item,0xd108,0x4641,0x4a05,0x4291,0xd304,0x4a04,
              0x4291,0xd201,0x4804,0x4770,0x4b04,0x4718,0x46c0)
        fresh(hook,pack('<14HIIII',*body,*FIELDS,ROM+row,follow))
        follow=ROM+hook+1
    pack_into('<I',out,ENTRY,follow)
    return bytes(out)

if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
