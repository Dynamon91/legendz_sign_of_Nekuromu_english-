#!/usr/bin/env python3
"""Remove only the duplicate Japanese Volcanic Path arrival subtitle."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

BASE = 'f0ed60d423609fa67446801676f4b50648fa946c2ef612c2a71eeca9d2d6707b'
TABLE = 0x18d1800
ROW = TABLE + 12 * 12

def build(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError('Expected the verified Agadia Fire Crystal build.')
    if unpack_from('<I', source, 0xbe030) != (0x098d1800,):
        raise ValueError('Unexpected arrival text table.')
    if unpack_from('<3I', source, ROW) != (0x08280af8, 0x082803c4, 0x08280b06):
        raise ValueError('Unexpected Volcanic Path arrival row.')
    if source[0x280b04:0x280b06] != b'\xff\xff':
        raise ValueError('Expected an empty string immediately before the English label.')
    expected = tuple(0 if c == ' ' else 0xa4 + ord(c) - ord('A') for c in 'VOLCANIC PATH') + (0xffff,)
    if unpack_from('<14H', source, 0x280b06) != expected:
        raise ValueError('Unexpected English arrival label.')
    output = bytearray(source)
    pack_into('<I', output, ROW, 0x08280b04)
    return bytes(output)

if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    patched = build(args.source.read_bytes())
    with args.output.open('xb') as f:
        f.write(patched)
    print(sha256(patched).hexdigest())
