#!/usr/bin/env python3
"""Localize two speaker nameplates and the Daraos arrival banner."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

BASE = '3eec66d9165794ee3987c932f6c6f109557fe3ee3be826b0beb074a2dda6fcb1'
ROM = 0x08000000
ROW = 0x18D19BC
NATIVE = (0x08280F12, 0x0828057A, 0x08280F20)
SPEAKER = 0xFC6E6C
NAME = 0x081DED5C
TITLE_SLOT = 0x1000A40
NAME_SLOT = 0x1000A60
WOMAN_PTR, WOMAN_OLD, WOMAN_SLOT = 0xFC6E58, 0x081DED28, 0x1000A80

def glyphs(text):
    return [0 if c == ' ' else 0xa4+ord(c)-65 if c.isupper() else 0x2d5+ord(c)-97
            for c in text]

def build(src):
    if sha256(src).hexdigest() != BASE:
        raise ValueError('Expected the verified Small Shrine chest development build.')
    if unpack_from('<3I', src, ROW) != NATIVE:
        raise ValueError('Unexpected Daraos arrival row.')
    if unpack_from('<13H', src, NATIVE[2]-ROM-2) != (0xffff, *glyphs('DARAOS VILL'), 0xffff):
        raise ValueError('Unexpected native English banner.')
    if unpack_from('<I', src, SPEAKER) != (NAME,):
        raise ValueError('Unexpected Merchant speaker pointer.')
    if unpack_from('<6H', src, NAME-ROM) != (12,80,3,22,46,0xffff):
        raise ValueError('Unexpected Merchant speaker text.')
    if unpack_from('<I', src, WOMAN_PTR) != (WOMAN_OLD,):
        raise ValueError('Unexpected Daraos speaker pointer.')
    if unpack_from('<6H', src, WOMAN_OLD-ROM) != (5,62,1,11,46,0xffff):
        raise ValueError('Unexpected Japanese nameplate for Old Woman.')
    out = bytearray(src)
    for off, glyph in ((TITLE_SLOT, [0xffff, *glyphs('DARAOS VILLAGE'), 0xffff]),
                       (NAME_SLOT, [*glyphs('Merchant'), 0xffff]),
                       (WOMAN_SLOT, [*glyphs('Old Woman'), 0xffff])):
        if src[off:off+2*len(glyph)] != b'\xff'*(2*len(glyph)):
            raise ValueError('Unexpected occupied glyph space.')
        pack_into(f'<{len(glyph)}H', out, off, *glyph)
    pack_into('<3I', out, ROW, ROM+TITLE_SLOT, NATIVE[1], ROM+TITLE_SLOT+2)
    pack_into('<I', out, SPEAKER, ROM+NAME_SLOT)
    pack_into('<I', out, WOMAN_PTR, ROM+WOMAN_SLOT)
    return bytes(out)

if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    patched = build(args.source.read_bytes())
    with args.output.open('xb') as f:
        f.write(patched)
    print(sha256(patched).hexdigest())
