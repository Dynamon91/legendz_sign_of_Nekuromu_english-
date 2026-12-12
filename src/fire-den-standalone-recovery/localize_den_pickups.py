#!/usr/bin/env python3
"""Localize HP Essence and Fire Crystal field pickups without editing item behavior."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from

BASE = 'c76259d147bd5fb1e68d6d3ddb417995a92f68c9005e1e508649ed38a1474328'
ROM = 0x08000000
ENTRY = 0x108d04
PRIOR = 0x09fbbc01  # Preserve earlier field-pickup fixes.
ITEMS = (
    (41, 'Crit Stone', 0x151d334, 0x1dabb0, (13, 41, 61, 11, 25, 2, 12, 65535)),
    (49, 'HP Essence', 0x151d3d4, 0x1daec2, (171,179,25,35,20,65535)),
    (29, 'Fire Crystal', 0x151d244, 0x1da758, (108,25,13,2,12,80,3,65535)),
)

def build(source, without_crit=False):
    if sha256(source).hexdigest() != BASE:
        raise ValueError("Expected the verified Undersea/Dragon's Den checkpoint build.")
    if unpack_from('<I', source, ENTRY) != (PRIOR,):
        raise ValueError('Unexpected item lookup hook.')
    out = bytearray(source)

    def allocate(at, data):
        if source[at:at+len(data)] != b'\xff' * len(data):
            raise ValueError(f'Unexpected nonempty reservation at {at:#x}.')
        out[at:at+len(data)] = data

    previous = PRIOR
    for i, (item, label, old_row, old_text, original) in enumerate(ITEMS[1:] if without_crit else ITEMS):
        hook = 0x1e99c00 + 0x70*i
        row, glyphs = hook + 0x30, hook + 0x48
        if unpack_from('<I', source, old_row) != (ROM + old_text,):
            raise ValueError(f'Unexpected pointer for item {item}.')
        if unpack_from(f'<{len(original)}H', source, old_text) != original:
            raise ValueError(f'Unexpected display record for item {item}.')
        encoded = [0 if c == ' ' else 0xa4+ord(c)-65 if c.isupper() else 0x2d5+ord(c)-97
                   for c in label]
        allocate(glyphs, pack(f'<{len(encoded)+1}H', *encoded, 0xffff))
        allocate(row, pack('<I', ROM + glyphs) + source[old_row+4:old_row+20])
        # Filter r0 by item and r8 by native field pickup script family.
        # Return a display-only row; otherwise tail-call the previous lookup.
        body = (0x2800 | item, 0xd108, 0x4641, 0x4a05, 0x4291, 0xd304, 0x4a04,
                0x4291, 0xd201, 0x4804, 0x4770, 0x4b04, 0x4718, 0x46c0)
        allocate(hook, pack('<14HIIII', *body, 0x0821e394, 0x0821ed1e, ROM+row, previous))
        previous = ROM + hook + 1
    pack_into('<I', out, ENTRY, previous)
    return bytes(out)

if __name__ == '__main__':
    p = ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('output', type=Path)
    p.add_argument('--without-crit', action='store_true', help='Recreate the earlier Cure battle test build.')
    a = p.parse_args()
    patched = build(a.source.read_bytes(), a.without_crit)
    with a.output.open('xb') as f:
        f.write(patched)
    print(sha256(patched).hexdigest())
