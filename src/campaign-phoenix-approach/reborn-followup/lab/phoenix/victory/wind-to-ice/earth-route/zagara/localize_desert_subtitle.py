#!/usr/bin/env python3
"""Suppress the duplicate Japanese arrival subtitle without changing TALIS-CAN DESERT."""
import argparse
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

BASE = '3790568d5ed8c6ae8e3c31db24451a2c663ec88e2a38d8dd5ed670159d990653'
ROW = 0x18D1AC4
POINTERS = (0x082812C6, 0x0828070E, 0x082812D8)
TITLE = bytes.fromhex('ff ff b7 00 a4 00 af 00 ac 00 b6 00 d8 00 a6 00 a4 00 b1 00 00 00 a7 00 a8 00 b6 00 a8 00 b5 00 b7 00 ff ff')

def build(src):
    if sha256(src).hexdigest() != BASE:
        raise ValueError('Expected the pinned Phoenix campaign build.')
    if unpack_from('<3I', src, ROW) != POINTERS or src[0x2812d6:0x2812d6 + len(TITLE)] != TITLE:
        raise ValueError('Unexpected Talis-Can Desert title record.')
    out = bytearray(src)
    pack_into('<I', out, ROW, 0x082812D6)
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
