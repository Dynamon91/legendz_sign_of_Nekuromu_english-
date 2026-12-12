#!/usr/bin/env python3
"""Localize the Dew Vial field pickup without editing item behavior."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from

BASE = 'bf655ed5827162d59ca78846bd6058b8db9f91bfdbf4ecc896e4c5b9342d07d6'
ROM = 0x08000000
ENTRY = 0x108d04
PRIOR = 0x09e99ce1  # Preserve earlier field-pickup fixes.
ITEMS = (
    (2, 'Dew Vial', 0x151d028, 0x1d9c7c, (42, 2, 13, 2, 25, 10, 63, 46, 65535)),
)

def build(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError("Expected the verified Volcano banner build.")
    if unpack_from('<I', source, ENTRY) != (PRIOR,):
        raise ValueError('Unexpected item lookup hook.')
    out = bytearray(source)

    def allocate(at, data):
        if source[at:at+len(data)] != b'\xff' * len(data):
            raise ValueError(f'Unexpected nonempty reservation at {at:#x}.')
        out[at:at+len(data)] = data

    previous = PRIOR
    for i, (item, label, old_row, old_text, original) in enumerate(ITEMS):
        hook = 0x1e99d50 + 0x70*i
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
    a = p.parse_args()
    patched = build(a.source.read_bytes())
    with a.output.open('xb') as f:
        f.write(patched)
    print(sha256(patched).hexdigest())
