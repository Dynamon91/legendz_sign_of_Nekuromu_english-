#!/usr/bin/env python3
"""Use the field name Antidote for the real Stormwyrm battle loot."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from

BASES = {
    '199752f9fc7c3d387426085e4f916be40c0ec4257ae066b0cd041c81dafd4672': 0x09e99f91,
    'dd17830b1047950192d8d991a8a130d41c8b191505c632c8a6a6aa2f532de605': 0x09e9a091,
}
ROM, ENTRY = 0x08000000, 0x108d04
HOOK, ROW, TEXT = 0x1e9a190, 0x1e9a1c0, 0x1e9a1d8
ITEM_ROW = 0x151d000 + 14 * 20
BATTLE_FOUND = 0x083371ba


def build(base):
    prior = BASES.get(sha256(base).hexdigest())
    if not prior:
        raise ValueError('Expected the verified ticket or Centaur campaign.')
    assert unpack_from('<I', base, ENTRY) == (prior,)
    assert base[ITEM_ROW:ITEM_ROW+20].hex() == 'aea11d08b8a11d08dea11d084000140004000000'
    assert unpack_from('<5H', base, 0x1da1ae) == (0x3d, 8, 9, 0xc, 0xffff)
    assert base[BATTLE_FOUND-ROM:BATTLE_FOUND-ROM+12].hex() == 'a001a101a201a301efffffff'
    desc, gfx, _, width = (n-ROM for n in unpack_from('<4I', base, 0xfc81d4))
    assert (desc, gfx, width) == (0x1731000, 0x1720000, 0x2cff42)
    codes = (0xa4, 0x350, 0x353, 0x34e, 0x34b, 0x351, 0x353, 0x34c)
    for c, code in zip('Antidote', codes, strict=True):
        donor = 0xa4 if c == 'A' else 0x2d5+ord(c)-97
        assert base[desc+20*code:desc+20*(code+1)] == base[desc+20*donor:desc+20*(donor+1)]
    assert sum(base[width+c] for c in codes) <= 100
    out = bytearray(base)

    def fresh(addr, data):
        if base[addr:addr+len(data)] != b'\xff'*len(data):
            raise ValueError(f'Busy patch reservation at {addr:#x}')
        out[addr:addr+len(data)] = data

    fresh(TEXT, pack('<9H', *codes, 0xffff))
    fresh(ROW, pack('<I', ROM+TEXT)+base[ITEM_ROW+4:ITEM_ROW+20])
    # Match item 14 and the battle Found script. Leave all other callers
    # (including the existing field Antidote labels) on their previous path.
    words = (0x280e, 0xd105, 0x4641, 0x4a03, 0x4291, 0xd101,
             0x4802, 0x4770, 0x4b02, 0x4718)
    fresh(HOOK, pack('<10HIII', *words, BATTLE_FOUND, ROM+ROW, prior))
    pack_into('<I', out, ENTRY, ROM+HOOK+1)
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
