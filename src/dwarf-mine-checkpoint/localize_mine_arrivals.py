#!/usr/bin/env python3
"""Remove duplicate Japanese at Kalahari East and Dwarf's Mine."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into,unpack_from

BASE='fb23c3d06b4c9d3931df1237966c52612a540af0aad34e476ad1f444601c191d'
ROM=0x08000000
TABLE=0x18d1800
ROWS=(
    (17,(0x08280bc4,0x08280418,0x08280bd8),"DWARF'S MINE"),
    (19,(0x08280c16,0x08280440,0x08280c2a),"KALAHARI EAST"),
)

def build(source):
    if sha256(source).hexdigest()!=BASE:
        raise ValueError('Expected the verified Desert Cavern development ROM.')
    if unpack_from('<I',source,0xbe030)!=(ROM+TABLE,):
        raise ValueError('Unexpected arrival text table.')
    out=bytearray(source)
    for i,expected,label in ROWS:
        at=TABLE+i*12
        if unpack_from('<3I',source,at)!=expected:
            raise ValueError(f'Unexpected arrival row {i}.')
        en=expected[2]-ROM
        codes=tuple(0 if c==' ' else 0xe9 if c=="'" else 0xa4+ord(c)-65 for c in label)+(0xffff,)
        if source[en-2:en]!=b'\xff\xff' or unpack_from(f'<{len(codes)}H',source,en)!=codes:
            raise ValueError(f'Unexpected arrival strings in row {i}.')
        pack_into('<I',out,at,expected[2]-2)
    return bytes(out)

if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
