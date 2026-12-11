#!/usr/bin/env python3
"""Stage two actor-specific battle notices in place, keeping native cell counts."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

ROM = 0x08000000
RECORDS = ((0xfc9568, 0x336d1e, 0xffec), (0xfc956c, 0x336d34, 0xffeb))
STOCK = (26, 304, 265, 285, 316, 47, 21, 2, 198)
# ": No move" using the native colon, half-width English letters and space.
# The expanded actor name is drawn by the existing battle routine.
ENGLISH = (0xec, 0, 0xb1, 0x2e3, 0, 0x2e1, 0x2e3, 0x2ea, 0x2d9)

def build(src: bytes) -> bytes:
    if len(src) < 16 * 1024**2 or src[0xac:0xb0] != b"BLVJ" or src[0xbc] != 0:
        raise ValueError("Expected Legendz BLVJ revision 0.")
    if len(ENGLISH) != len(STOCK):
        raise ValueError("Translated notice does not fit the native record.")
    for ref, addr, actor in RECORDS:
        pointer = (ROM + addr).to_bytes(4, "little")
        if src[ref:ref+4] != pointer or src.count(pointer) != 1:
            raise ValueError(f"Unexpected reference at 0x{ref:x}.")
        if unpack_from("<11H", src, addr) != (actor, *STOCK, 0xffff):
            raise ValueError(f"Unexpected native notice at 0x{addr:x}.")
    out = bytearray(src)
    for _, addr, _ in RECORDS:
        pack_into("<9H", out, addr+2, *ENGLISH)
    return bytes(out)

def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    result = build(args.source.read_bytes())
    with args.output.open("xb") as file:
        file.write(result)
    print(sha256(result).hexdigest())

if __name__ == "__main__":
    main()
