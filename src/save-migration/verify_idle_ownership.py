#!/usr/bin/env python3
"""Compare a settled Doll with its earlier quest record without editing saves.

Inputs are mGBA libretro snapshots from BLVJ rev. 0 and a 128 KiB battery.
Optional output creates *disposable copies* of the cold snapshot. It never
changes the ROM, original snapshots or battery. Do not use the copies for play.
"""
import argparse
from hashlib import sha256
from pathlib import Path
from struct import unpack_from

EWRAM = 0x21000
ACTIVE = EWRAM + 0x386ED
KEY = EWRAM + 0x3874C
DOLL = EWRAM + 0x3FBC0
DOLL_END = DOLL + 128
ERASED = bytes([255]) * 128
STATE_SIZES = (462912, 528448)


def fnv1a(data):
    h = 0x811C9DC5
    for value in data:
        h = ((h ^ value) * 0x01000193) & 0xFFFFFFFF
    return h


def inspect(battery, settled, cold):
    if len(battery) != 131072 or battery[:4] != b'TAKA':
        raise ValueError('Expected a 128 KiB BLVJ battery starting with TAKA')
    if len(settled) not in STATE_SIZES or len(cold) not in STATE_SIZES:
        raise ValueError('Unexpected mGBA libretro snapshot size')
    key = settled[KEY:KEY + 8]
    if settled[ACTIVE] or cold[ACTIVE] or key != cold[KEY:KEY + 8] or not any(key):
        raise ValueError('Both snapshots must be idle and share the last quest key')
    matches = []
    for pos in range(0x1B000, 0x1D000, 256):
        rec = battery[pos:pos + 256]
        if (rec[:12] == b'DQM\x02' + key
                and unpack_from('<I', rec, 140)[0] == fnv1a(rec[4:140])
                and rec[144:] == b'\xff' * 112):
            matches.append((pos, rec[12:140]))
    if len(matches) != 1:
        raise ValueError('Expected exactly one valid departure record for this key')
    addr, departure = matches[0]
    claimed = settled[DOLL:DOLL_END]
    if claimed in (ERASED, bytes(128), departure) or cold[DOLL:DOLL_END] != ERASED:
        raise ValueError('Expected updated live Doll and blank cold Doll')
    if claimed in battery:
        raise ValueError('This battery already contains the full settled payload')
    return addr, {'blank': ERASED, 'invalid': bytes(128),
                  'departure': departure, 'settled': claimed}


def main():
    arg = argparse.ArgumentParser(description=__doc__)
    for name in ('battery', 'settled', 'cold'):
        arg.add_argument(name, type=Path)
    arg.add_argument('--fixtures', type=Path, help='optional new output directory')
    args = arg.parse_args()
    battery, settled, cold = (p.read_bytes() for p in (args.battery, args.settled, args.cold))
    addr, records = inspect(battery, settled, cold)
    print(f'Valid old journal record: {addr:#07x}')
    changes = sum(a != b for a, b in zip(records['departure'], records['settled']))
    print(f'{changes}/128 bytes differ between departure and settlement.')
    for name, rec in records.items():
        print(f'{name}: SHA256 {sha256(rec).hexdigest()}')
    if args.fixtures:
        args.fixtures.mkdir()
        for name, rec in records.items():
            copy = cold[:DOLL] + rec + cold[DOLL_END:]
            with (args.fixtures / f'{name}.state').open('xb') as f:
                f.write(copy)


if __name__ == '__main__':
    main()
