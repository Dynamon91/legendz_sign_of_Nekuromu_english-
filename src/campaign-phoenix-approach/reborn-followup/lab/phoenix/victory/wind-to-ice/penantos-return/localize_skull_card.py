#!/usr/bin/env python3
"""Translate the native Skull Card item name, preserving its item row and behavior."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from
from localize_palminia import BASE
from localize_tundra import build as prior_localization

ROW, JP, STORAGE = 0x151D000 + 27 * 20, 0x1DA698, 0x1000D40

def build(source, *, cumulative=True):
    if sha256(source).hexdigest() != BASE:
        raise ValueError("Expected the pinned campaign build")
    result = bytearray(prior_localization(source) if cumulative else source)
    if (unpack_from("<I", source, ROW) != (0x08000000+JP,)
            or unpack_from("<8H", source, JP) != (61,8,43,25,87,193,143,0xFFFF)):
        raise ValueError("Unexpected original Skull Card item row or text")
    words = tuple(0 if char == " " else 0xA4+ord(char)-65 if char.isupper()
                  else 0x2D5+ord(char)-97 for char in "Skull Card") + (0xFFFF,)
    if source[STORAGE:STORAGE+2*len(words)] != b"\xff"*(2*len(words)):
        raise ValueError("Item text storage is occupied")
    pack_into(f"<{len(words)}H", result, STORAGE, *words)
    pack_into("<I", result, ROW, 0x08000000+STORAGE)
    return bytes(result)

if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--isolated", action="store_true")
    args = parser.parse_args()
    patched = build(args.source.read_bytes(), cumulative=not args.isolated)
    with args.output.open("xb") as file:
        file.write(patched)
    print(sha256(patched).hexdigest())
