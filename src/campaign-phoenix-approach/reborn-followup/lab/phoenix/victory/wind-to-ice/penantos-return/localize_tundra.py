#!/usr/bin/env python3
"""Align the Tundra Path arrival title with the menu and remove its Japanese subtitle."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from
from localize_palminia import BASE
from localize_nuckelavee import build as prior_localization

ROW = 0x18D1A40
STOCK = (0x082810D8, 0x0828063C, 0x082810E6)
STORAGE = 0x1000D00

def glyphs(string):
    table = {" ": 0, "'": 0xE9}
    return tuple(table[c] if c in table else 0xA4 + ord(c) - ord("A") for c in string)

def build(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError("Expected the pinned campaign build")
    result = bytearray(prior_localization(source))
    old = glyphs("TUNDRA'S PATH")
    if unpack_from("<3I", source, ROW) != STOCK:
        raise ValueError("Unexpected Tundra title row")
    if unpack_from(f"<{len(old)+2}H", source, STOCK[2]-0x08000000-2) != (0xFFFF,*old,0xFFFF):
        raise ValueError("Unexpected original English banner")
    title = (0xFFFF, *glyphs("TUNDRA PATH"), 0xFFFF)
    if source[STORAGE:STORAGE+2*len(title)] != b"\xff"*(2*len(title)):
        raise ValueError("Title storage is occupied")
    pack_into(f"<{len(title)}H", result, STORAGE, *title)
    pack_into("<3I", result, ROW, 0x08000000+STORAGE, STOCK[1], 0x08000002+STORAGE)
    return bytes(result)

if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    patched = build(args.source.read_bytes())
    with args.output.open("xb") as file:
        file.write(patched)
    print(sha256(patched).hexdigest())
