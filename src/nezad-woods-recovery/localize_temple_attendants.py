#!/usr/bin/env python3
"""Localize the two Nezad temple attendant nameplates."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from

BASE = '09077f61ed9801c05833841713b23798b3bb364b44a3ea6f74144c371b3e7a70'
ROM = 0x08000000
ROWS = (
    (0xfc6e68, 0x1ded56, 0x1fbbd70, (0x20,0xa,0xffff), "Acolyte"),
    (0xfc6e64, 0x1ded4c, 0x1fbbd90, (0xc,0x2e,0x6,0x2e,0xffff), "Priest"),
)

def build(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError('Expected the verified Celeqiurs Woods development ROM.')
    output = bytearray(source)
    for pointer, stock, reserved, expected, label in ROWS:
        if (unpack_from('<I',source,pointer)!=(ROM+stock,) or
            unpack_from(f'<{len(expected)}H',source,stock)!=expected):
            raise ValueError(f'Unexpected native {label} nameplate.')
        if len(label)>8:
            raise ValueError(f"{label} would draw past the cleared nameplate.")
        chars=tuple(0xa4+ord(c)-65 if c.isupper() else 0x2d5+ord(c)-97 for c in label)
        payload=pack(f'<{len(chars)+1}H',*chars,0xffff)
        if source[reserved:reserved+len(payload)]!=b'\xff'*len(payload):
            raise ValueError(f'{label} reservation is occupied.')
        output[reserved:reserved+len(payload)]=payload
        pack_into('<I',output,pointer,ROM+reserved)
    return bytes(output)

if __name__ == '__main__':
    p = ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('output', type=Path)
    a = p.parse_args()
    patched = build(a.source.read_bytes())
    with a.output.open('xb') as f:
        f.write(patched)
    print(sha256(patched).hexdigest())
