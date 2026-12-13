#!/usr/bin/env python3
"""Fit the Command Hexadragon move-reorder header to its native 12 glyphs."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from

BASE = '34b331af19ba4601eee32d8486909ee666b307e0ecc73d1135aa590e39bc4a57'
ROM = 0x08000000
REF, ORIGINAL, ROW = 0x3caa70, 0x3c92e8, 0x1fbbdc0
NATIVE = (0x5b,0x70,0x7f,0x8f,0x6e,0x58,0x5c,0x8f,0x78,0x85,0x7f,0xffff)
LABEL = 'Command Hexa'

def build(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError('Expected the pinned Fire Trial development build.')
    if unpack_from('<I',source,REF) != (ROM+ORIGINAL,):
        raise ValueError('Unexpected move-reorder name reference.')
    if unpack_from('<12H',source,ORIGINAL) != NATIVE:
        raise ValueError('Unexpected native Command Hexadragon full name.')
    # The long second name and all other species/profile table fields stay native.
    if len(LABEL) > 12:
        raise ValueError('The reorder header can display only twelve glyphs.')
    def glyph(c):
        return 0 if c==' ' else 0xa4+ord(c)-65 if c.isupper() else 0x2d5+ord(c)-97
    data=pack(f'<{len(LABEL)+1}H',*map(glyph,LABEL),0xffff)
    if source[ROW:ROW+len(data)] != b'\xff'*len(data):
        raise ValueError('Name reservation occupied.')
    output=bytearray(source)
    output[ROW:ROW+len(data)]=data
    pack_into('<I',output,REF,ROM+ROW)
    return output

if __name__ == '__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:
        f.write(patched)
    print(sha256(patched).hexdigest())
