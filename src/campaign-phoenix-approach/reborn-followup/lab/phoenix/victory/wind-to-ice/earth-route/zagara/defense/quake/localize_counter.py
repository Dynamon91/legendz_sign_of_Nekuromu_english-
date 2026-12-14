#!/usr/bin/env python3
"""Replace the original battle counter caption without altering combat."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from
BASE = '3790568d5ed8c6ae8e3c31db24451a2c663ec88e2a38d8dd5ed670159d990653'
ROM, POINTER, SOURCE, FREE = 0x08000000, 0xFC9544, 0x336C7C, 0x1000F40
SOURCE_GLYPHS = (87,84,127,97,193,198,0xffff)
LABEL = 'Counter'
DESC, GRAPHICS, WIDTH = 0x1731000, 0x1720000, 0x2cff42

def build(src):
    if (sha256(src).hexdigest() != BASE or
        unpack_from('<I', src, POINTER) != (ROM+SOURCE,) or
        unpack_from('<7H', src, SOURCE) != SOURCE_GLYPHS or
        tuple(unpack_from('<I',src,p)[0]-ROM for p in (0xfc81d4,0xfc81d8,0xfc81e0))
            != (DESC,GRAPHICS,WIDTH) or
        src[FREE:FREE+2*(len(LABEL)+1)] != b'\xff'*(2*(len(LABEL)+1))):
        raise ValueError('Expected the pinned build, verified stock caption and empty glyph slot.')
    dst = bytearray(src)
    words = []
    for c, code in zip(LABEL, range(0x374, 0x374+len(LABEL))):
        donor = {'C':0xa6, '!':0x2f0}.get(c, 0x2d5+ord(c)-97)
        descriptor = src[DESC+20*donor:DESC+20*(donor+1)]
        at = DESC+20*code
        if descriptor[:12].hex() != '080008000000004000000000' or src[at:at+20] != b'\xff'*20:
            raise ValueError('Unexpected donor or occupied battle glyph slot.')
        right = 0
        for q, tile in enumerate(unpack_from('<4H', descriptor, 12)):
            start = GRAPHICS+2+32*tile
            if start+32 > DESC:
                raise ValueError('Glyph tile outside graphics bank.')
            for j, pixels in enumerate(src[start:start+32]):
                x = 2*(j%4)+8*(q%2)
                if pixels&15: right=max(right,x+1)
                if pixels>>4: right=max(right,x+2)
        dst[at:at+20] = descriptor
        dst[WIDTH+code] = min(right+1, 16)
        words.append(code)
    if sum(dst[WIDTH+c] for c in words) > sum(src[WIDTH+c] for c in SOURCE_GLYPHS[:-1]):
        raise ValueError('Counter label wider than original.')
    pack_into(f'<{len(words)+1}H', dst, FREE, *words, 0xffff)
    pack_into('<I', dst, POINTER, ROM+FREE)
    return bytes(dst)

if __name__ == '__main__':
    p = ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('output', type=Path)
    a = p.parse_args()
    patched = build(a.source.read_bytes())
    with a.output.open('xb') as f:
        f.write(patched)
    print(sha256(patched).hexdigest())
