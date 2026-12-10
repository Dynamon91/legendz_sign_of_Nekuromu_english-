#!/usr/bin/env python3
"""Use the native inventory name Flame Card in the battle Found ticker."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from

BASE = '5dab15273fc34d29c5015872450cb0b7b9279aa250574b584db1e67801cb5922'
ROM = 0x08000000
ENTRY, PRIOR = 0x108d04, 0x09e998b1
HOOK, ROW, TEXT = 0x1e99900, 0x1e99930, 0x1e96aa0
STOCK, NATIVE = 0x151d1b8, 0x1da49e

def build(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError('Expected the verified elemental battle-cue development ROM.')
    if (unpack_from('<I', source, ENTRY) != (PRIOR,) or
        unpack_from('<I', source, STOCK) != (ROM + NATIVE,) or
        unpack_from('<8H', source, NATIVE) != (0x1e, 0x19, 5, 0x19, 0x57, 0xc1, 0x8f, 0xffff)):
        raise ValueError('Unexpected native Flame Card record or previous item hook.')
    output = bytearray(source)
    def allocate(at, data):
        if source[at:at + len(data)] != b'\xff' * len(data):
            raise ValueError(f'Occupied reservation: {at:#x}')
        output[at:at + len(data)] = data

    glyph = {c: i for i, c in enumerate(' !-DEFLSWacdefghiklnoprtuwTmsy', 0x305)}
    glyph['C'] = 0xa6
    label = 'Flame Card'
    allocate(TEXT, pack('<11H', *(glyph[c] for c in label), 0xffff))
    allocate(ROW, pack('<I', ROM + TEXT) + source[STOCK + 4:STOCK + 20])
    # Match item 22 only in the native battle Found renderer. All other
    # callers use the previous item lookup and see the original behavior.
    body = (0x2816, 0xd105, 0x4641, 0x4a03, 0x4291, 0xd101, 0x4802, 0x4770, 0x4b02, 0x4718)
    allocate(HOOK, pack('<10HIII', *body, 0x083371ba, ROM + ROW, PRIOR))
    pack_into('<I', output, ENTRY, ROM + HOOK + 1)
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
