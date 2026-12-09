"""Localize the existing-save New Game and save prompts without changing choices."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from

BASES = {
    'c920dd0f17700ec2a442685d45842f3331a3cf403f65860e2d7d28c5297f600a',
    'e26cb841224f948765f937075bcb7197c252f9196c9341676633f682f385bc70',
    '2ea5fc2f5e2f17a1e708ea181d206e9c84d077926ab3f53a75d6355b33ce68a5',
}
ROM, REF, TABLE = 0x08000000, 0xFD13BC, 0x1797B00
PAGES = (
    (0x633938, 'Start over with', 'a new game?'),
    (0x633970, 'Starting over', 'means your Dolls'),
    (0x6339ac, 'must be reset to', 'use them again.'),
    (0x6339ee, "Get Hexadragon's", 'Doll ready.'),
    (0x633a2e, 'Please reset it', 'before you play.'),
    (0x633a6a, 'Ready to begin?', None),
    (0x633a8e, 'One Legendz is', 'out on a quest.'),
    (0x633ace, 'A new game will', 'end that quest.'),
    (0x633b14, 'Start anyway?', None),
    (0x633b30, 'All right.', "We'll stay here."),
    (0x633b6c, 'All right.', "Let's start."),
    (0x6337f0, "Saving game...", "Don't turn off."),
    (0x633834, "Game data saved.", None),
)
PUNCT = {' ':0, '?':0x2f1, '.':0x2f2, ',':0x2f3, "'":0x2f4}


def code(c):
    if 'a' <= c <= 'z':
        return 0x2d5 + ord(c) - ord('a')
    if 'A' <= c <= 'Z':
        return 0xa4 + ord(c) - ord('A')
    return PUNCT[c]


def build(src):
    if sha256(src).hexdigest() not in BASES:
        raise ValueError('Expected the verified Windhome preview or capacity lab')
    out = bytearray(src)
    dst = TABLE
    for i, (old, first, second) in enumerate(PAGES):
        ref = REF + 4*i
        assert unpack_from('<I', src, ref)[0] == ROM+old
        assert len(first) <= 16 and (second is None or len(second) <= 16)
        words = [code(ch) for ch in first]
        if second is not None:
            words += [0xfffd] + [code(ch) for ch in second]
        words += [0xfffe]
        raw = pack('<'+'H'*len(words), *words)
        assert out[dst:dst+len(raw)] == b'\xff'*len(raw)
        out[dst:dst+len(raw)] = raw
        pack_into('<I', out, ref, ROM+dst)
        dst += len(raw)
    return out


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    patched = build(args.source.read_bytes())
    with args.output.open('xb') as f:
        f.write(patched)
