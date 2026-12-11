#!/usr/bin/env python3
"""Give the existing battle-entry 'appears!' art room after dynamic names."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

BASE = 'dac6ae3a03088eb33664c75af3ec3aab42c4d940bb8f021a1830a1047c6c1f9f'
DESC, GFX = 0x1e9a000, 0x1e80000
GLYPHS = range(0x1b1, 0x1b6)
TILES = tuple(range(1748,1765)) + (0,1765,0)

def build(src):
    if sha256(src).hexdigest() != BASE:
        raise ValueError('Expected the verified Kraken/Daraos build.')
    assert unpack_from('<2I', src, 0xfc81d4) == (0x09e9a000,0x09e80000)
    assert unpack_from('<I', src, 0xfc95d8) == (0x09736018,)
    assert unpack_from('<7H', src, 0x1736018) == (0xffeb,*GLYPHS,0xffff)
    actual = tuple(t for a in GLYPHS for t in unpack_from('<4H',src,DESC+20*a+12))
    assert actual == TILES
    reserved=3000
    for a in range(0x342):
        assert not any(reserved <= t < reserved+20 for t in unpack_from('<4H',src,DESC+20*a+12))
    width, height, dx = 80, 16, 6
    strip = [bytearray(width) for _ in range(height)]
    for j,tile in enumerate(actual):
        x,y = 16*(j//4)+8*(j%2),8*((j%4)//2)
        off=GFX+2+32*tile
        for k,b in enumerate(src[off:off+32]):
            row,col = divmod(k,4)
            strip[y+row][x+2*col:x+2*col+2] = bytes((b&15,b>>4))
    assert all(not any(row[-dx:]) for row in strip)
    strip = [bytes(dx)+row[:-dx] for row in strip]
    out=bytearray(src)
    # Copy, rather than edit, art shared with other glyphs. Counts and
    # timing stay intact; only these five glyph rows point to the new art.
    for j in range(len(actual)):
        x,y = 16*(j//4)+8*(j%2),8*((j%4)//2)
        new=bytes(row[i]|(row[i+1]<<4) for row in strip[y:y+8] for i in range(x,x+8,2))
        tile=reserved+j if any(new) else 0
        if tile:
            off=GFX+2+32*tile
            assert src[off:off+32]==b'\xff'*32
            out[off:off+32]=new
        pack_into('<H',out,DESC+20*(GLYPHS[j//4])+12+2*(j%4),tile)
    return bytes(out)

if __name__ == '__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('output',type=Path)
    a=p.parse_args()
    out=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(out)
    print(sha256(out).hexdigest())
