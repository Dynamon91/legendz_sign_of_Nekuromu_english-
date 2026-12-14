#!/usr/bin/env python3
"""Use the English Boy nameplate in the pinned campaign lab ROM."""
import argparse
import hashlib
from pathlib import Path
import struct
BASE = '3790568d5ed8c6ae8e3c31db24451a2c663ec88e2a38d8dd5ed670159d990653'

def build(data):
    if hashlib.sha256(data).hexdigest() != BASE:
        raise ValueError('Expected the exact pinned campaign lab ROM.')
    source, pointer, destination = 0x1ded34, 0xfc6e5c, 0x1000be0
    stock = struct.pack('<6H', 5, 20, 10, 25, 10, 0xffff)
    title = struct.pack('<4H', 0xa4+1, *(0x2d5+ord(c)-97 for c in 'oy'), 0xffff)
    if (data[source:source+len(stock)] != stock or
            struct.unpack_from('<I', data, pointer)[0] != 0x08000000+source or
            data[destination:destination+len(title)] != b'\xff'*len(title)):
        raise ValueError('Unexpected source record, pointer, or occupied destination.')
    out = bytearray(data)
    struct.pack_into('<I', out, pointer, 0x08000000+destination)
    out[destination:destination+len(title)] = title
    return out

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    patched = build(args.source.read_bytes())
    with args.output.open('xb') as f:
        f.write(patched)
    print(hashlib.sha256(patched).hexdigest())
