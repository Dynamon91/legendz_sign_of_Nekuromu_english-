#!/usr/bin/env python3
"""Hide the duplicate Japanese Mountain subtitle without modifying its English art."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

BASE = '49ae20a4c6362a797caa0b98523867e03452396504f503d712034dbd23aa762c'
ROM = 0x08000000
REF = 0xfc9908
TITLE, SUBTITLE, PALETTE, TILES = 0x33c212, 0x33c2cc, 0x33c302, 0x33c324
HEADER = (32,18,0,16384,0,0,32768,16,4,0,16400,0,6,0,16,16,8,0)
OLD = (44,45,47,48,46,49,50,51,52)
BLANK = 5


def build(src):
    if sha256(src).hexdigest() != BASE:
        raise ValueError('Expected the verified Power Stone development build.')
    if unpack_from('<4I', src, REF) != tuple(ROM + x for x in (TITLE,SUBTITLE,PALETTE,TILES)):
        raise ValueError('Unexpected Mountain banner asset pointers.')
    if SUBTITLE + 54 != PALETTE or unpack_from('<27H',src,SUBTITLE) != HEADER+OLD:
        raise ValueError('Unexpected Mountain subtitle map.')
    blank = TILES + 2 + BLANK*32
    if src[blank:blank+32] != bytes(32):
        raise ValueError('The replacement tile is not transparent.')
    out = bytearray(src)
    pack_into('<9H',out,SUBTITLE+len(HEADER)*2,*([BLANK]*9))
    return bytes(out)


if __name__ == '__main__':
    p = ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('output',type=Path)
    args = p.parse_args()
    patched = build(args.source.read_bytes())
    with args.output.open('xb') as f:
        f.write(patched)
    print(sha256(patched).hexdigest())
