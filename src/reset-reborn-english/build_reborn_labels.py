#!/usr/bin/env python3
"""Localize the tested Reborn/Reset readers, preserving all native Doll data."""
import argparse
import hashlib
from pathlib import Path
import string
import struct

ROM = 0x08000000
BASE = "e52c6b32fc04cfb3aa2ee34612135643b0d49a43821e1fbd6b5cc89f23c21b03"
STOCK, STOP = 0x3c9b20, 0x3cb500
SHORT, DETAILS = 0x173c000, 0x17a4000
TABLE, POOL, END = 0x1200000, 0x1201a00, 0x1204000
RESET_LABELS = ((0xfd06f4, 0x8632ab0, "Lv ", 3),
                (0xfd06fc, 0x8632ab6, "Name:", 7),
                (0xfd0704, 0x8632ac4, "Owner:", 7))
ORIGINS = ((0xfd06ec, 0x86344d4, "*Nekuromu"),
           (0xfd06f0, 0x86344ba, "*Trial Isle"))
GLYPH = {c: 0xa4+i for i,c in enumerate(string.ascii_uppercase)}
GLYPH.update({c: 0x2d5+i for i,c in enumerate(string.ascii_lowercase+" !?.,'-&()+:/@")})
GLYPH.update({" ": 0, "*": 0xd3})


def pointer(buf, off):
    return struct.unpack_from("<I", buf, off)[0]


def build(src):
    if hashlib.sha256(src).hexdigest() != BASE:
        raise ValueError("Expected the pinned recovery lab build.")
    if src[TABLE:END] != b"\xff"*(END-TABLE):
        raise ValueError("Destination is not erased.")
    out = bytearray(src)

    def put(off, old, new):
        if pointer(src, off) != old:
            raise ValueError(f"Unexpected reference at {off:#x}")
        struct.pack_into("<I", out, off, new)

    def read_label(pos):
        words = []
        while len(words) <= 12:
            w = struct.unpack_from("<H", src, pos)[0]
            if w == 0xffff:
                return words
            words.append(w)
            pos += 2
        raise ValueError("Long Doll name in the existing English table.")

    cursor = POOL
    cache = {}

    def add(words):
        nonlocal cursor
        words = tuple(words)
        if words not in cache:
            blob = struct.pack(f"<{len(words)}H", *words)
            if cursor+len(blob) > END:
                raise ValueError("Out of patch space.")
            out[cursor:cursor+len(blob)] = blob
            cache[words] = ROM+cursor
            cursor += len(blob)
        return cache[words]

    out[TABLE:TABLE+STOP-STOCK] = src[STOCK:STOP]
    count = 0
    for i in range(0, STOP-STOCK-27, 28):
        english = pointer(src, DETAILS+i)
        # Reuse the already-localized display entries. For unmapped rows
        # leave the original pointers, rather than inventing a species name.
        if not ROM+0x17a6000 <= english < ROM+0x17a8000:
            continue
        words = read_label(english-ROM)
        # The greeting copies exactly 13 halfwords before template expansion.
        # Pad to that length as this reader does not stop at the terminator.
        struct.pack_into("<I", out, TABLE+i, add(words+[0xffff]*(13-len(words))))
        count += 1
    assert count == 189

    # Short portrait name (8 cells), full greeting and reset name (12 cells).
    put(0xa40d0, ROM+STOCK, ROM+SHORT)
    put(0xcdb48, ROM+STOCK, ROM+TABLE)
    put(0xe7fec, ROM+STOCK, ROM+TABLE)
    for pos, original, label, width in RESET_LABELS:
        assert len(label) <= width
        put(pos, original, add([GLYPH[c] for c in label.ljust(width)]))
    for pos, original, label in ORIGINS:
        assert len(label) <= 12
        put(pos, original, add([GLYPH[c] for c in label]+[0xffff]))
    return out


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("output", type=Path)
    a = p.parse_args()
    patched = build(a.source.read_bytes())
    with a.output.open("xb") as f:
        f.write(patched)
    print(hashlib.sha256(patched).hexdigest())
