#!/usr/bin/env python3
"""Read-only inventory of the BLVJ stock credits stream. Never writes a ROM."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from pathlib import Path
from struct import iter_unpack, unpack_from

STOCK = 'aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556'
START, STOP = 0x9d81f8, 0x9d8a61
REFERENCE = 0xf0998
INTERIOR_WORD = 0xbaafe4
BUS = 0x08000000
EXPECTED_TAGS = {0xfd: 294, 0xf1: 85, 0xf2: 18, 0xf3: 17, 0xff: 1}


def audit(src):
    if sha256(src).hexdigest() != STOCK:
        raise ValueError('This read-only audit expects unmodified Japanese BLVJ revision 0.')
    if unpack_from('<I', src, REFERENCE) != (BUS + START,):
        raise ValueError('Credits reference changed.')
    data = src[START:STOP]
    if data[-1] != 0xff or [i for i, b in enumerate(data) if b == 0xff] != [len(data) - 1]:
        raise ValueError('Unexpected credits terminator.')
    if {b: data.count(b) for b in EXPECTED_TAGS} != EXPECTED_TAGS:
        raise ValueError('Unexpected credits tag counts.')
    glyph_probes = {
        0x9d827d: bytes([26, 41, 25, 0, 31, 10, 20]),
        0x9d828d: bytes([27, 39, 2, 0, 40, 46]),
    }
    for off, sig in glyph_probes.items():
        if src.find(sig) != off or src.count(sig) != 1:
            raise ValueError('A staff-name probe no longer uniquely identifies the stream.')
    refs = [
        i * 4 for i, (word,) in enumerate(iter_unpack('<I', src))
        if BUS + START <= word < BUS + STOP
    ]
    if refs != [REFERENCE, INTERIOR_WORD]:
        raise ValueError('An unexpected aligned ROM word points into the credits stream.')
    return {
        'stream': f'{START:#08x}:{STOP:#08x}',
        'length': len(data),
        'stream_sha256': sha256(data).hexdigest(),
        'aligned_reference': f'{REFERENCE:#08x}',
        'aligned_interior_word': f'{INTERIOR_WORD:#08x}',
        'observed_tag_bytes': {f'{b:02x}': n for b, n in EXPECTED_TAGS.items()},
        'F1_followers': dict(sorted(Counter(f'{data[i+1]:02x}' for i,b in enumerate(data) if b == 0xf1).items())),
        'F2_followers': dict(sorted(Counter(f'{data[i+1]:02x}' for i,b in enumerate(data) if b == 0xf2).items())),
    }


def main():
    import json
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('stock', type=Path)
    print(json.dumps(audit(parser.parse_args().stock.read_bytes()), indent=2))


if __name__ == '__main__':
    main()
