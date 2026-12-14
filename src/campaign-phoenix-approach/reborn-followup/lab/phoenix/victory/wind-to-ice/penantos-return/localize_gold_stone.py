#!/usr/bin/env python3
"""Translate the native Gold Stone item name, preserving its item row and behavior."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from
from localize_palminia import BASE
from localize_skull_card import build as prior_localization

ROW, JP, STORAGE = 0x151D000 + 61 * 20, 0x1DB28E, 0x1000D80

def build(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError("Expected the pinned campaign build")
    result = bytearray(prior_localization(source))
    if (unpack_from("<I", source, ROW) != (0x08000000+JP,)
            or unpack_from("<9H", source, JP) != (133,193,122,143,94,101,193,127,0xFFFF)):
        raise ValueError("Unexpected original Gold Stone item row or text")
    words = tuple(0 if char == " " else 0xA4+ord(char)-65 if char.isupper()
                  else 0x2D5+ord(char)-97 for char in "Gold Stone") + (0xFFFF,)
    if source[STORAGE:STORAGE+2*len(words)] != b"\xff"*(2*len(words)):
        raise ValueError("Item text storage is occupied")
    pack_into(f"<{len(words)}H", result, STORAGE, *words)
    pack_into("<I", result, ROW, 0x08000000+STORAGE)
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
