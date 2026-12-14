#!/usr/bin/env python3
"""Use the same full English speaker name for both forms of Nuckelavee."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from
from localize_palminia import BASE, build as localize_palminia

GLYPHS = (102, 159, 89, 120, 145, 193, 0xFFFF)
SPEAKER_TABLES = (0x3CAD64, 0x1739244, 0x173D244, 0x1793244, 0x18C3244,
                  0x1201244, 0x1785244, 0x17A5244)
STOCK = (0x083C95CC, 0x083C95DA)
STORAGE = 0x1000CA0

def english(text):
    return tuple((0xA4 + ord(c) - ord("A") if c.isupper() else
                  0x2D5 + ord(c) - ord("a")) for c in text)

def build(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError("Expected the pinned campaign build")
    result = bytearray(localize_palminia(source))
    for pointer in STOCK:
        if unpack_from("<7H", source, pointer - 0x08000000) != GLYPHS:
            raise ValueError("Unexpected original Japanese record")
    name = (*english("Nuckelavee"), 0xFFFF)
    if source[STORAGE:STORAGE + len(name) * 2] != b"\xff" * (len(name) * 2):
        raise ValueError("Speaker text storage is occupied")
    for row in SPEAKER_TABLES:
        for i, pointer in enumerate(unpack_from("<2I", source, row)):
            if pointer not in STOCK:
                offset = pointer - 0x08000000
                if unpack_from("<8H", source, offset) != english("Nuckelav"):
                    raise ValueError(f"Unexpected speaker pointer in row {row:#x}")
                if unpack_from("<H", source, offset + 16)[0] not in (0xFFFF, english("e")[0]):
                    raise ValueError("Unexpected English speaker suffix")
            pack_into("<I", result, row + 4*i, 0x08000000 + STORAGE)
    if (unpack_from("<I", source, 0xFC6E3C)[0] != 0x081DECD2
            or unpack_from("<7H", source, 0x1DECD2) != GLYPHS):
        raise ValueError("Unexpected shared first-form nameplate")
    pack_into("<I", result, 0xFC6E3C, 0x08000000 + STORAGE)
    pack_into(f"<{len(name)}H", result, STORAGE, *name)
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
