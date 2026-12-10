#!/usr/bin/env python3
"""Use the existing English Counter caption for the retaliation variant."""
import argparse
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

BASE = 'd44c6cfa2677bd2e97771a0fcfa3b334bbb2da5d50a1042b870371b2473446d4'
RETALIATION, COUNTER = 0xfc9564, 0xfc95f0

def build(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError('Expected the verified Dragon’s Den chests build.')
    if unpack_from('<I', source, RETALIATION) != (0x08336d12,):
        raise ValueError('Unexpected retaliation caption reference.')
    if unpack_from('<6H', source, 0x336d12) != (12,6,4,12,0xc6,0xffff):
        raise ValueError('Unexpected original retaliation caption.')
    if unpack_from('<I', source, COUNTER) != (0x09736032,):
        raise ValueError('Unexpected English counter reference.')
    out = bytearray(source)
    pack_into('<I', out, RETALIATION, 0x09736032)
    return bytes(out)

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('output', type=Path)
    a = p.parse_args()
    result = build(a.source.read_bytes())
    with a.output.open('xb') as f:
        f.write(result)
    print(sha256(result).hexdigest())
