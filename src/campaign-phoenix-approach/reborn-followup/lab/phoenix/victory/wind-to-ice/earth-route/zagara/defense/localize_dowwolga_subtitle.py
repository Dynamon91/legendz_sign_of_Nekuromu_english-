#!/usr/bin/env python3
"""Suppress the duplicate Japanese arrival subtitle without changing DOWWOLGA RAVINE."""
import argparse
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

BASE = '3790568d5ed8c6ae8e3c31db24451a2c663ec88e2a38d8dd5ed670159d990653'
ROW = 0x18D1AB8
POINTERS = (0x08281290, 0x082806F6, 0x082812A6)
TITLE = bytes.fromhex('ffffa700b200ba00ba00b200af00aa00a4000000b500a400b900ac00b100a800ffff')

def build(src):
    if sha256(src).hexdigest() != BASE:
        raise ValueError('Expected the pinned Phoenix campaign build.')
    if unpack_from('<3I', src, ROW) != POINTERS or src[0x2812a4:0x2812a4 + len(TITLE)] != TITLE:
        raise ValueError('Unexpected Dowwolga Ravine title record.')
    out = bytearray(src)
    pack_into('<I', out, ROW, 0x082812A4)
    return bytes(out)

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('output', type=Path)
    a = p.parse_args()
    patched = build(a.source.read_bytes())
    with a.output.open('xb') as f:
        f.write(patched)
    print(sha256(patched).hexdigest())
