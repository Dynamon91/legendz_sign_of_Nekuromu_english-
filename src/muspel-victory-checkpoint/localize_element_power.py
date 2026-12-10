#!/usr/bin/env python3
"""Translate the six native battle cues that announce an elemental field."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from

BASE = '4501f0963c8db2c623676c80f4182a46f99574656c9fbe1f242b59eeded15d6c'
ROM = 0x08000000
POINTER = 0xfc9684
ORIGINAL = 0x33729e
BANK = 0x1e96a00
ELEMENTS = ((0x11f, 'Fire'), (0x122, 'Earth'), (0x120, 'Wind'),
            (0x121, 'Water'), (0x123, 'Light'), (0x124, 'Dark'))

def glyph(c):
    if c == ' ':
        return 0
    if c == '!':
        return 0x2f0
    if 'A' <= c <= 'Z':
        return ord(c) - ord('A') + 0xa4
    if 'a' <= c <= 'z':
        return ord(c) - ord('a') + 0x2d5
    raise ValueError(f'Unsupported glyph: {c}')

def build(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError('Expected the verified Muspel nameplate development ROM.')
    out = bytearray(source)
    cursor = BANK
    for i, (native, name) in enumerate(ELEMENTS):
        ref = POINTER + i * 4
        orig = ORIGINAL + i * 10
        if (unpack_from('<I', source, ref) != (ROM + orig,) or
            unpack_from('<5H', source, orig) != (native, 0x19, 0x125, 0xc6, 0xffff)):
            raise ValueError(f'Unexpected native message: {name}')
        text = f'{name} power!'
        payload = pack(f'<{len(text) + 1}H', *map(glyph, text), 0xffff)
        if source[cursor:cursor + len(payload)] != b'\xff' * len(payload):
            raise ValueError('Battle cue reservation is occupied.')
        out[cursor:cursor + len(payload)] = payload
        pack_into('<I', out, ref, ROM + cursor)
        cursor += len(payload)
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
