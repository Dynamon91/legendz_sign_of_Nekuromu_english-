#!/usr/bin/env python3
"""Translate the generic girl speaker nameplate without changing her dialogue."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

BASE = 'fd2b690d9183fe4e440ccf9310f13e51a932dde262307cae939bb3339160c6d2'
REF, ROW = 0xfc6e60, 0x1ded40
NATIVE = (0x05, 0x2e, 0x15, 0x19, 0x0a, 0xffff)

def build(src: bytes) -> bytes:
    if sha256(src).hexdigest() != BASE:
        raise ValueError('Expected the verified Agadia and volcanic passage build.')
    if unpack_from('<I',src,REF) != (0x08000000+ROW,) or unpack_from('<6H',src,ROW) != NATIVE:
        raise ValueError('Unexpected Japanese girl speaker record.')
    out = bytearray(src)
    # "Girl": English G and the existing lower-case i, r, l; retain row size.
    pack_into('<6H',out,ROW,0xaa,0x2dd,0x2e6,0x2e0,0,0xffff)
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
