#!/usr/bin/env python3
"""Separate the dynamic enemy name from the English 'appears!' caption."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

BASE = 'f8910fabecc466068eb549c4e89d07aba4ee75c0f3db16b8376ed1ca1e5b664f'
REF, OLD, NEW = 0xfc95d8, 0x1736018, 0x1e9a220
NATIVE = (0xffeb, 0x1b1, 0x1b2, 0x1b3, 0x1b4, 0x1b5, 0xffff)

def build(src: bytes) -> bytes:
    if sha256(src).hexdigest() != BASE:
        raise ValueError('Expected the verified poison ticker build.')
    if unpack_from('<I',src,REF) != (0x08000000+OLD,) or unpack_from('<7H',src,OLD) != NATIVE:
        raise ValueError('Unexpected variable-name entry caption.')
    if src[0x1731000:0x1731014].hex() != '0800080000000040000000000000000000000000' or src[0x2cff42] != 8:
        raise ValueError('Expected a transparent eight-pixel space.')
    if src[NEW:NEW+16] != b'\xff'*16:
        raise ValueError('Reserved caption storage is occupied.')
    out = bytearray(src)
    pack_into('<8H',out,NEW,NATIVE[0],0,*NATIVE[1:])
    pack_into('<I',out,REF,0x08000000+NEW)
    return bytes(out)

if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('source',type=Path)
    parser.add_argument('output',type=Path)
    args = parser.parse_args()
    patched = build(args.source.read_bytes())
    with args.output.open('xb') as f:
        f.write(patched)
    print(sha256(patched).hexdigest())
