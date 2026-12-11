#!/usr/bin/env python3
"""Make a disposable renderer fixture: route attack notifications to No move.

This does not simulate or prove the no-move battle condition. Never apply
the fixture to a release file or use it for a gameplay certification.
"""
from argparse import ArgumentParser
from pathlib import Path
from struct import unpack_from, pack_into
from hashlib import sha256

ROM = 0x08000000
ROWS = ((0xfc94c4, 0x336a32, 0x336d1e, 0xffec),
        (0xfc9534, 0x336c42, 0x336d34, 0xffeb),
        (0xfc95a8, 0x336e54, 0x336d34, 0xffeb))
BASES = ("5c292b18ce90da407ad21f07312761b9fcf88ca277d3e2cc7a5e44cb15235ad7",
         "e08c621601c8903accd92e9385dd64b3660065b88b7033a7e5a62c35905a14bc")

def build(src):
    if sha256(src).hexdigest() not in BASES:
        raise ValueError("Expected one of the two restored preview test builds.")
    out = bytearray(src)
    for ref, old, target, actor in ROWS:
        if unpack_from('<I', src, ref) != (ROM + old,) or any(
                unpack_from('<H', src, row) != (actor,) for row in (old, target)):
            raise ValueError("Unexpected attack or caption reference.")
        pack_into('<I', out, ref, ROM + target)
    return bytes(out)

if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("output", type=Path)
    a = p.parse_args()
    with a.output.open("xb") as f:
        f.write(build(a.source.read_bytes()))
