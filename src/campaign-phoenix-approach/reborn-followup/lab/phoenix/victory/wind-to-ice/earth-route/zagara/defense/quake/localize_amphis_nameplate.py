#!/usr/bin/env python3
"""Use native English glyphs for the human-form Amphis nameplate."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

ROM = 0x08000000
BASE = '3790568d5ed8c6ae8e3c31db24451a2c663ec88e2a38d8dd5ed670159d990653'
ROWS = (
    (0xFC6E40, 0x1DECE0, (82,127,109,155,94,144,85,102), 0x1000F20, 'Amphis'),
)

def build(src):
    if sha256(src).hexdigest() != BASE:
        raise ValueError('Expected exact pinned Phoenix campaign ROM.')
    out = bytearray(src)
    for ptr, off, stock, free, text in ROWS:
        glyphs = [0xa4+ord(text[0])-65, *(0x2d5+ord(c)-97 for c in text[1:]), 0xffff]
        if (unpack_from('<I', src, ptr) != (ROM+off,) or
            unpack_from(f'<{len(stock)+1}H', src, off) != (*stock,0xffff) or
            src[free:free+2*len(glyphs)] != b'\xff'*(2*len(glyphs))):
            raise ValueError(f'Stock name or unused slot did not match for {text}.')
        pack_into(f'<{len(glyphs)}H', out, free, *glyphs)
        pack_into('<I', out, ptr, ROM+free)
    return bytes(out)

if __name__ == '__main__':
    p = ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('output', type=Path)
    a = p.parse_args()
    patched = build(a.source.read_bytes())
    with a.output.open('xb') as f:
        f.write(patched)
    print(sha256(patched).hexdigest())
