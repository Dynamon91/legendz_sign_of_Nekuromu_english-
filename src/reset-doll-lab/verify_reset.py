"""Read-only comparison of batteries from the experimental Reset Doll lab."""
import argparse
from pathlib import Path
from struct import unpack_from


def fnv(data):
    h = 0x811C9DC5
    for b in data:
        h = ((h ^ b) * 0x01000193) & 0xFFFFFFFF
    return h


def compare(seed, cancel, late_cancel, control, reset, cold_cancel, cold_reset):
    assert all(len(s) == 131072 and s[:4] == b'TAKA'
               for s in (seed, cancel, late_cancel, control, reset, cold_cancel, cold_reset))
    assert seed == cancel == late_cancel == cold_cancel
    assert reset == cold_reset
    assert seed[:0x1B000] == reset[:0x1B000]  # includes the campaign
    assert reset[:0x1D000] == control[:0x1D000]
    assert reset[0x1E000:] == control[0x1E000:] == seed[0x1E000:]
    assert control[0x1D000:0x1E000] == seed[0x1D000:0x1E000]
    assert reset[0x1B000:0x1D000] == b'\xff'*8192  # fixture's existing quest journal
    candidate = bytearray(seed[0x1D000:0x1E000])
    changes = []
    for n in range(0, len(candidate), 256):
        s = candidate[n:n+256]
        if (s[:4] == b'DQS1' and s[144:] == b'\xff'*112
                and unpack_from('<I', s, 140)[0] == fnv(s[4:140])):
            candidate[n] = 0
            changes.append(0x1D000+n)
    assert len(changes) >= 2
    assert reset[0x1D000:0x1E000] == candidate
    print('Verified reset changed only expected bytes; marked', *(hex(n) for n in changes))


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    for name in ('seed', 'cancel', 'late_cancel', 'control', 'reset', 'cold_cancel', 'cold_reset'):
        p.add_argument(name, type=Path)
    args = p.parse_args()
    compare(*(x.read_bytes() for x in vars(args).values()))
