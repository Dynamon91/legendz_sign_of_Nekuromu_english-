"""Check the cartridge save and RAM evidence for a same-core Auto-Quest QA run."""
from argparse import ArgumentParser
from pathlib import Path
from struct import unpack_from

BANK = 0x10000
START, END, SLOT = 0x1b000, 0x1d000, 0x100
KEY, XP = 0x3874c, 0x389d0
TAG = b'DQM\x02'
ERASED = b'\xff' * SLOT


def require(ok, message):
    if not ok:
        raise ValueError(message)


def verify(before, departed, returned, before_ram, departure_ram, return_ram, reopened_ram):
    for image in (before, departed, returned):
        require(len(image) == 2 * BANK and image[:4] == b'TAKA', 'Expected a Legendz 128 KiB battery save.')
    for ram in (before_ram, departure_ram, return_ram, reopened_ram):
        require(len(ram) == 0x40000, 'Expected a 256 KiB EWRAM dump.')
    changed = [o for o in range(START, END, SLOT) if before[o:o+SLOT] != departed[o:o+SLOT]]
    require(len(changed) == 1, 'Expected exactly one new journal record (non-rollover fixture).')
    pos = changed[0]
    record = departed[pos:pos+SLOT]
    require(before[pos:pos+SLOT] == ERASED and record[:4] == TAG, 'Expected an append to an erased slot.')
    require(record[4:12] == departure_ram[KEY:KEY+8] and record[4:12] != before_ram[KEY:KEY+8],
            'The new record key does not match the live departing quest.')
    fnv = 2166136261
    for byte in record[4:140]:
        fnv = ((fnv ^ byte) * 16777619) & 0xffffffff
    require(unpack_from('<I',record,140)[0] == fnv and record[144:] == ERASED[144:],
            'Invalid checksum or padding in new record.')
    require(before[BANK:START] == departed[BANK:START] and before[END:] == departed[END:],
            'Unexpected departure changes outside the journal in the added bank.')
    require(departed[BANK:] == returned[BANK:], 'The journal or added bank changed on return.')
    a,b,c,d = [unpack_from('<I',r,XP)[0] for r in (before_ram,departure_ram,return_ram,reopened_ram)]
    require(a == b < c == d, 'XP did not increase on return and persist after reopening.')
    return pos, record[4:12].hex(), a, c


def main():
    parser = ArgumentParser(description=__doc__)
    for n in ('before','departed','returned','before_ram','departure_ram','return_ram','reopened_ram'):
        parser.add_argument(n, type=Path)
    try:
        pos, key, a, b = verify(*(p.read_bytes() for p in vars(parser.parse_args()).values()))
    except (OSError,ValueError) as err:
        parser.exit(1, f'{err}\n')
    print(f'Append at 0x{pos:x}, key {key}; XP {a} -> {b} (+{b-a}), persisted after reopening.')


if __name__ == '__main__':
    main()
