#!/usr/bin/env python3
"""Use the inventory's English label for the Gray Cave Miracle Shard pickup."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from

BASE = '2a9b4a725cfbf4f695c42fe7e8db98ae76ab514ea1fbf045d53f28da0482559a'
ROM = 0x08000000
ENTRY, PRIOR = 0x108d04, 0x09e9a191
STOCK, NATIVE = 0x151d08c, 0x1d9ebe
HOOK, ROW, TEXT = 0x1e9a280, 0x1e9a2c0, 0x1e9a300

def build(src: bytes) -> bytes:
    if sha256(src).hexdigest() != BASE:
        raise ValueError('Expected the verified Nezad development base.')
    if unpack_from('<I', src, ENTRY) != (PRIOR,):
        raise ValueError('Unexpected item lookup chain.')
    if (unpack_from('<I',src,STOCK)!=(ROM+NATIVE,)
        or unpack_from('<8H',src,NATIVE)!=(7,14,7,25,6,9,39,0xffff)):
        raise ValueError('Unexpected stock item 7 label.')
    out = bytearray(src)

    def fresh(addr, data):
        if src[addr:addr+len(data)] != b'\xff'*len(data):
            raise ValueError(f'Busy patch reservation at {addr:#x}')
        out[addr:addr+len(data)] = data

    label='Miracle Shard'
    glyphs=[0 if c==' ' else 0xa4+ord(c)-65 if c.isupper() else 0x2d5+ord(c)-97 for c in label]
    fresh(TEXT,pack('<14H',*glyphs,0xffff))
    fresh(ROW,pack('<I',ROM+TEXT)+src[STOCK+4:STOCK+20])
    # Match item 7 and only the native field pickup script family in r8.
    # Battle loot, inventory, and item attributes keep their previous paths.
    body=(0x2807,0xd108,0x4641,0x4a05,0x4291,0xd304,0x4a04,
          0x4291,0xd201,0x4804,0x4770,0x4b04,0x4718,0x46c0)
    fresh(HOOK,pack('<14HIIII',*body,0x0821e394,0x0821ed1e,ROM+ROW,PRIOR))
    pack_into('<I',out,ENTRY,ROM+HOOK+1)
    return bytes(out)

if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('source',type=Path)
    parser.add_argument('output',type=Path)
    args = parser.parse_args()
    patched = build(args.source.read_bytes())
    with args.output.open('xb') as f:
        f.write(patched)
    print(sha256(patched).hexdigest())
