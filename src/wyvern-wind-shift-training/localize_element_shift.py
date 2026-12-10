#!/usr/bin/env python3
"""Translate the seven Shift Element battle announcements, display only."""
import argparse
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from

BASE = '6a2c2c402543ac7c9665b699f5cd0d644c2ac850c14e9770fb99d4f1a5d87666'
STOCK = 0x336abe
TABLE = 0xfc94e4
TEXT = 0x1e96700
GBA = 0x08000000
ELEMENTS = ('Fire', 'Wind', 'Water', 'Earth', 'Light', 'Dark', 'Neutral')
GLYPHS = {c: i for i,c in enumerate(' !-DEFLSWacdefghiklnoprtuwTmsy',0x305)}
GLYPHS['N'] = 0xb1

def build(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError('Expected the verified mine-chest development ROM.')
    out = bytearray(source)
    addr = TEXT
    for i, element in enumerate(ELEMENTS):
        ptr = TABLE+4*i
        old = STOCK+24*i
        expected = ((0x11f+i if i<6 else 0x132),0x19,0x5d,0x6d,0x65,0x55,0x7b,0x73,0x7f,0x65,0xc6,0xffff)
        if unpack_from('<I',source,ptr) != (GBA+old,) or unpack_from('<12H',source,old)!=expected:
            raise ValueError(f'Unexpected Shift Element entry {i}.')
        label = f'{element} shift!'
        words = [GLYPHS[c] for c in label]+[0xffff]
        raw = pack(f'<{len(words)}H',*words)
        if source[addr:addr+len(raw)]!=b'\xff'*len(raw):
            raise ValueError('Shift text reservation is occupied.')
        out[addr:addr+len(raw)] = raw
        pack_into('<I',out,ptr,GBA+addr)
        addr += len(raw)
    return bytes(out)

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('output',type=Path)
    a=p.parse_args()
    rom=build(a.source.read_bytes())
    with a.output.open('xb') as f:
        f.write(rom)
    print(sha256(rom).hexdigest())
