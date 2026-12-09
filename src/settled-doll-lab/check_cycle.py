"""Verify the standalone DQS1 records against three actual mGBA sessions."""
import argparse
from hashlib import sha256
from pathlib import Path
from struct import unpack_from

BANK = 0x1D000
END = 0x1E000
RAM_DOLL = 0x60BC0


def fnv(data):
    h = 0x811C9DC5
    for b in data:
        h = ((h ^ b) * 0x01000193) & 0xFFFFFFFF
    return h


def records(data, lo, hi, magic):
    assert len(data) == 131072 and data[:4] == b'TAKA'
    result = {}
    for i in range(lo, hi, 256):
        s = data[i:i+256]
        if s == b'\xff'*256:
            continue
        assert s[:4] == magic and s[144:] == b'\xff'*112, hex(i)
        assert unpack_from('<I', s, 140)[0] == fnv(s[4:140]), hex(i)
        key = s[4:12]
        assert key not in result, hex(i)
        result[key] = s[12:140]
    return result


def compare(first, departed, second, first_control, second_control,
            first_state, second_state):
    for actual, control in ((first, first_control), (second, second_control)):
        assert len(actual) == len(control) == 131072
        assert actual[:BANK] == control[:BANK] and actual[END:] == control[END:]
    settled = lambda s: records(s, BANK, END, b'DQS1')
    active = lambda s: records(s, 0x1B000, BANK, b'DQM\x02')
    one = settled(first)
    two = settled(second)
    assert len(one) == 1 and len(two) == 2 and settled(departed) == one
    assert departed[:BANK] != first[:BANK] and departed[BANK:] == first[BANK:]
    assert active(first).items() <= active(departed).items()
    assert active(departed) == active(second)
    assert one.items() <= two.items()
    a, b = next(iter(one)), next(iter(two.keys() - one.keys()))
    assert first_state[0x596ed] == second_state[0x596ed] == 0
    assert first_state[0x5974c:0x59754] == a and second_state[0x5974c:0x59754] == b
    for key, data, state in ((a, first, first_state), (b, second, second_state)):
        current = settled(data)[key]
        assert current == state[RAM_DOLL:RAM_DOLL+128]
        assert current != active(data)[key]
        print('settled', key.hex(), sha256(current).hexdigest())
    print('Two current Doll records; both campaign saves and all other sectors match.')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    for name in ('first', 'departed', 'second', 'first_control', 'second_control',
                 'first_state', 'second_state'):
        p.add_argument(name, type=Path)
    args = p.parse_args()
    compare(*(x.read_bytes() for x in vars(args).values()))
