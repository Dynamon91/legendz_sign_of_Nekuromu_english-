#!/usr/bin/env python3
"""Clean Geyser and Desert terrain captions, Nezad’s arrival, and its Elder nameplate."""
import argparse
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

BASE = '0b9da63d49b1988d63907354cc0267f93a72e099b04aba078262cb5c6c3858fe'
GEYSER_REF = 0xfc98f8
GEYSER_LAYOUT = 0x33bb70
GEYSER_TILES = 0x33bbf2
GEYSER_EXPECTED = (48,20,0,28,29,30,31,35,36,37,38,32,33,39,40,34,41,42,43,44,45,46,47,48)
BLANK = 4

def build(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError('Expected the verified Volcanic Path development ROM.')
    if unpack_from('<4I',source,GEYSER_REF) != (0x0833baf4,0x0833bb70,0x0833bbce,0x0833bbf0):
        raise ValueError('Unexpected Geyser asset row.')
    if source[GEYSER_LAYOUT:GEYSER_LAYOUT+4] != b'\x30\x00\x2a\x00':
        raise ValueError('Unexpected Japanese Geyser layout.')
    at = GEYSER_LAYOUT+4+42
    if unpack_from('<24H',source,at) != GEYSER_EXPECTED:
        raise ValueError('Unexpected Japanese Geyser tile indices.')
    if source[GEYSER_TILES+32*BLANK:GEYSER_TILES+32*(BLANK+1)] != bytes(32):
        raise ValueError('Expected transparent Geyser tile 4.')
    out = bytearray(source)
    pack_into('<24H',out,at,*([BLANK]*24))
    # Desert: this dedicated tile list ends at its palette, not at the first sprite.
    if unpack_from('<4I',source,0xfc98d8) != (0x0833ad6e,0x0833adea,0x0833ae32,0x0833ae54):
        raise ValueError('Unexpected Desert asset row.')
    desert = (32,33,36,37,38,39,34,35,40,41,42,43,44,45,46,4)
    if source[0x33adea:0x33adee] != b'\x20\x00\x24\x00' or unpack_from('<16H',source,0x33ae12) != desert:
        raise ValueError('Unexpected Desert subtitle layout.')
    if source[0x33ae56+4*32:0x33ae56+5*32] != bytes(32):
        raise ValueError('Expected transparent Desert tile 4.')
    pack_into('<16H',out,0x33ae12,*([4]*16))
    # Nezad's stock English banner is truncated; write the chapter spelling in fresh space.
    row, bank = 0x18d1800+16*12, 0x1e96580
    if unpack_from('<I',source,0xbe030) != (0x098d1800,) or unpack_from('<3I',source,row) != (0x08280ba0,0x0828040a,0x08280bac):
        raise ValueError('Unexpected Nezad arrival row.')
    def upper(word):
        return tuple(0 if c==' ' else 0xa4+ord(c)-65 for c in word)+(0xffff,)
    if unpack_from('<12H',source,0x280bac) != upper('NEZADO VILL') or source[0x280baa:0x280bac] != b'\xff\xff':
        raise ValueError('Unexpected Nezad arrival strings.')
    new = upper('NEZAD VILLAGE')
    if source[bank:bank+2*len(new)] != b'\xff'*(2*len(new)):
        raise ValueError('Nezad label bank is occupied.')
    pack_into('<14H',out,bank,*new)
    pack_into('<I',out,row,0x08280baa)
    pack_into('<I',out,row+8,0x08000000+bank)
    # Native ちょうろう speaker tag, five glyphs. Story body unchanged.
    if unpack_from('<I',source,0xfc6e9c) != (0x081dede2,) or unpack_from('<6H',source,0x1dede2) != (0x11,0x50,3,0x2b,3,0xffff):
        raise ValueError('Unexpected Elder speaker tag.')
    pack_into('<6H',out,0x1dede2,0xa8,0x2e0,0x2d8,0x2d9,0x2e6,0xffff)
    return bytes(out)

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path); p.add_argument('output',type=Path)
    a = p.parse_args()
    patched = build(a.source.read_bytes())
    with a.output.open('xb') as f: f.write(patched)
    print(sha256(patched).hexdigest())
