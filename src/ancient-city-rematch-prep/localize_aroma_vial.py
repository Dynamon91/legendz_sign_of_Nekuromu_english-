#!/usr/bin/env python3
"""Use the native inventory name Aroma Vial in the battle Found ticker."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from

BASE = '0dfd4cc421f59d5828346f8c3ec6696d0f22638954337d5c4475b12b50a47904'
ROM = 0x08000000
ENTRY, PRIOR = 0x108d04, 0x09fbba01
HOOK, ROW, TEXT = 0x1fbbb00, 0x1fbbb30, 0x1fbbb60
STOCK, NATIVE = 0x151d0c8, 0x1da014
D, G, W = 0x1731000, 0x1720000, 0x2cff42


def build(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError('Expected the verified Warp Stone development build.')
    if (unpack_from('<I', source, ENTRY) != (PRIOR,) or
        unpack_from('<I', source, STOCK) != (ROM + NATIVE,) or
        unpack_from('<8H', source, NATIVE) != (6, 5, 0x28, 0x19, 0xa, 0x3f, 0x2e, 0xffff)):
        raise ValueError('Unexpected native Aroma Vial item or lookup.')
    if [unpack_from('<I', source, p)[0] for p in (0xfc81d4,0xfc81d8,0xfc81e0)] != [ROM+D,ROM+G,ROM+W]:
        raise ValueError('Unexpected battle font tables.')
    out = bytearray(source)
    def allocate(at,data):
        if source[at:at+len(data)] != b'\xff'*len(data):
            raise ValueError(f'Occupied reservation: {at:#x}')
        out[at:at+len(data)] = data

    label = 'Aroma Vial'
    glyph, advance = {},{}
    for alias,c in enumerate(sorted(set(label)), 0x3eb):
        original = 0 if c==' ' else 0xa4+ord(c)-65 if c.isupper() else 0x2d5+ord(c)-97
        desc = source[D+20*original:D+20*(original+1)]
        assert desc[:12].hex() == '080008000000004000000000'
        right = 0
        for q,j in enumerate(unpack_from('<4H',desc,12)):
            start=G+2+32*j
            assert start+32 <= D
            for i,b in enumerate(source[start:start+32]):
                if b&15: right=max(right, (i%4)*2+8*(q%2)+1)
                if b>>4: right=max(right, (i%4)*2+8*(q%2)+2)
        glyph[c]=alias
        advance[c]=4 if c==' ' else min(right+1,16)
        allocate(D+20*alias,desc)
        out[W+alias]=advance[c]
    assert sum(advance[c] for c in label)<=124
    allocate(TEXT,pack('<11H',*(glyph[c] for c in label),0xffff))
    allocate(ROW,pack('<I',ROM+TEXT)+source[STOCK+4:STOCK+20])
    # Match item 10 only in the native battle Found renderer.
    body=(0x280a,0xd105,0x4641,0x4a03,0x4291,0xd101,0x4802,0x4770,0x4b02,0x4718)
    allocate(HOOK,pack('<10HIII',*body,0x083371ba,ROM+ROW,PRIOR))
    pack_into('<I',out,ENTRY,ROM+HOOK+1)
    return bytes(out)


if __name__ == '__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
