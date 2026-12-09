"""Recheck emulator batteries, including second-sector cold restore and Reset."""
from argparse import ArgumentParser
from pathlib import Path
from struct import unpack_from
from full_fixtures import fnv

EXPECT = {'active-renewed-depart': 0x1D000, 'full-free': 0x1D000,
          'first-pinned': 0x1E000, 'both-pinned': None,
          'partial-unknown': None, 'damaged': None,
          'open-second': 0x1E000, 'upper-pinned': None, 'upper-middle': None}


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument('result_dir', type=Path)
    p.add_argument('--prefix', default='safe-')
    a = p.parse_args()
    root = a.result_dir
    ref = (root/'control/end.sav').read_bytes()

    def save(name):
        return (root/name/'end.sav').read_bytes()

    for n, changed in EXPECT.items():
        before = (root/(n+'.sav')).read_bytes()
        after = save(a.prefix+n)
        assert len(before) == len(after) == len(ref) == 131072, n
        assert after[:65536] == ref[:65536], (n, 'campaign')
        assert after[65536:0x1D000] == before[65536:0x1D000], (n, 'upper bank')
        assert after[0x1F000:] == before[0x1F000:], (n, 'last sector')
        for s in (0x1D000, 0x1E000):
            if s != changed:
                assert after[s:s+4096] == before[s:s+4096], (n, hex(s))
            else:
                row = after[s:s+4096]
                assert row[:4] == b'DQS1' and row[144:] == b'\xff'*(4096-144), n
                assert unpack_from('<I', row, 140)[0] == fnv(row[4:140]), n
                assert row[:144] == ref[0x1D000:0x1D090], n
        print(n, 'protected' if changed is None else f'wrote {changed:#x}')

    s = save(a.prefix+'first-pinned')
    assert save('restore-second') == s
    state = (root/'restore-second/2750.state').read_bytes()
    assert state[0x60BC0:0x60C40] == s[0x1E00C:0x1E08C]
    reset = save('reset-second')
    assert reset[:0x1B000] == s[:0x1B000] and reset[0x1F000:] == s[0x1F000:]
    assert reset[0x1B000:0x1D000] == b'\xff'*8192
    expected = bytearray(s[0x1D000:0x1F000])
    for i in [*range(0, 0x1000, 256), 0x1000]:
        assert expected[i] == 0x44
        expected[i] = 0
    assert reset[0x1D000:0x1F000] == expected
    print('Second-sector cold restore and confirmed Reset were verified.')


if __name__ == '__main__':
    main()
