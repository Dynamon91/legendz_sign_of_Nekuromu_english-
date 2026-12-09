"""Read-only comparison for the mGBA post-return capacity fixtures."""
from argparse import ArgumentParser
from pathlib import Path
from struct import unpack_from

BASE, END = 0x1D000, 0x1E000
NAMES = ('active-renewed-depart', 'dead', 'live', 'mixed', 'torn', 'corrupt', 'unknown')


def fnv(value):
    h = 0x811C9DC5
    for b in value:
        h = ((h ^ b) * 0x01000193) & 0xFFFFFFFF
    return h


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument('fixture_dir', type=Path)
    p.add_argument('--prefix', default='scoped-')
    a = p.parse_args()
    control = (a.fixture_dir / 'control' / 'end.sav').read_bytes()
    assert len(control) == 131072 and control[:4] == b'TAKA'
    result = {}
    for name in NAMES:
        before = (a.fixture_dir / (name+'.sav')).read_bytes()
        after = (a.fixture_dir / (a.prefix+name) / 'end.sav').read_bytes()
        assert len(before) == len(after) == len(control)
        assert before[:4] == b'TAKA'
        assert after[:BASE] == control[:BASE] and after[END:] == control[END:], name
        result[name] = after
        if name not in NAMES[:2]:
            assert before[BASE:END] == after[BASE:END], name
            print(name, 'protected')
    assert result[NAMES[0]] == result[NAMES[1]]
    s = result['dead']
    assert s[BASE:BASE+4] == b'DQS1'
    assert unpack_from('<I', s, BASE+140)[0] == fnv(s[BASE+4:BASE+140])
    assert s[BASE+144:END] == b'\xff'*(4096-144)
    state = (a.fixture_dir / (a.prefix+'dead') / '11825.state').read_bytes()
    assert s[BASE+12:BASE+140] == state[0x60bc0:0x60c40]
    print('Blank and reclaimed stores matched exactly, including the updated live Doll.')


if __name__ == '__main__':
    main()
