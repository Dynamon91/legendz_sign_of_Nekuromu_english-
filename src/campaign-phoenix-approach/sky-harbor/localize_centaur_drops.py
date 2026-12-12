#!/usr/bin/env python3
"""Localize three Centaur loot names only in the native battle reward formatter."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from

BASE = 'c011e107d973dc681ccf46cb3d48868e32240468f5d06a2105a821bbb164db85'
ROM, ENTRY, PRIOR = 0x08000000, 0x108d04, 0x09e99e31
HOOK, ROW, TEXT = 0x1e99e90, 0x1e99ec0, 0x1e99ed8
BATTLE_FOUND = 0x083371ba
DROPS = (
    (59, 'Rental Ticket', 'c6b11d08d8b11d0800b21d080000020009000000',
     (0x7b, 0x7f, 0x61, 0x7a, 0x62, 0x5a, 0x9f, 0x65, 0xffff)),
    (58, 'Service Ticket', '66b11d0878b11d08a0b11d080000020009000000',
     (0x5c, 0xc1, 0x91, 0x5e, 0x62, 0x5a, 0x9f, 0x65, 0xffff)),
    (43, 'Fairy Shoes', '7aac1d088aac1d08aaac1d0840002c0109000000',
     (0x26, 3, 0xe, 2, 0x19, 8, 0x12, 0xffff)),
)
CODES = {' ': 0x345, 'R': 0x35a, 'T': 0x35b, 'a': 0x34a, 'c': 0x35c,
         'e': 0x34c, 'i': 0x34e, 'k': 0x35d, 'l': 0x34f, 'n': 0x350, 't': 0x353,
         'S': 0x349, 'v': 0x35f, 'r': 0x352, 'F': 0x358, 'y': 0x359,
         'h': 0x34d, 'o': 0x351, 's': 0x30c}
NEW = frozenset('RTckvFy')


def build(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError('Expected the verified Clear Mind campaign build.')
    assert unpack_from('<I', source, ENTRY) == (PRIOR,)
    assert source[BATTLE_FOUND-ROM:BATTLE_FOUND-ROM+12].hex() == 'a001a101a201a301efffffff'
    desc, gfx, _, width = (n-ROM for n in unpack_from('<4I', source, 0xfc81d4))
    assert (desc, gfx, width) == (0x1731000, 0x1720000, 0x2cff42)
    out = bytearray(source)

    def fresh(addr, data):
        if source[addr:addr+len(data)] != b'\xff' * len(data):
            raise ValueError(f'Busy patch reservation at {addr:#x}')
        out[addr:addr+len(data)] = data

    for c, code in CODES.items():
        donor = 0 if c == ' ' else (0xa4+ord(c)-65 if c.isupper() else 0x2d5+ord(c)-97)
        data = source[desc+20*donor:desc+20*(donor+1)]
        at = desc+20*code
        if c not in NEW:
            assert source[at:at+20] == data
            continue
        right = 0
        for q, tile in enumerate(unpack_from('<4H', data, 12)):
            for i, b in enumerate(source[gfx+2+32*tile:gfx+2+32*(tile+1)]):
                if b:
                    right = max(right, 8*(q%2)+2*(i%4)+(2 if b>>4 else 1))
        assert 4 <= right <= 16
        fresh(at, data)
        out[width+code] = min(16, right+1)

    previous = PRIOR
    for j, (item, label, expected_row, expected_text) in enumerate(DROPS):
        row = 0x151d000 + item * 20
        assert source[row:row+20].hex() == expected_row
        name = unpack_from('<I', source, row)[0]-ROM
        assert unpack_from(f'<{len(expected_text)}H', source, name) == expected_text
        hook, new_row, text = (x+0x100*j for x in (HOOK, ROW, TEXT))
        codes = [CODES[c] for c in label]
        assert sum(out[width+i] for i in codes) <= 144
        fresh(text, pack(f'<{len(codes)+1}H', *codes, 0xffff))
        fresh(new_row, pack('<I', ROM+text)+source[row+4:row+20])
        # Filter both the item and native reward format. Preserve all earlier
        # lookups, including Clear Mind and field/chest rendering.
        words = (0x2800+item, 0xd105, 0x4641, 0x4a03, 0x4291, 0xd101,
                 0x4802, 0x4770, 0x4b02, 0x4718)
        fresh(hook, pack('<10HIII', *words, BATTLE_FOUND, ROM+new_row, previous))
        previous = ROM+hook+1
    pack_into('<I', out, ENTRY, previous)
    return bytes(out)


if __name__ == '__main__':
    p = ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('output', type=Path)
    args = p.parse_args()
    patched = build(args.source.read_bytes())
    with args.output.open('xb') as f:
        f.write(patched)
    print(sha256(patched).hexdigest())
