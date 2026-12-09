"""Generate disposable flight-save capacity variants in a new directory."""
from argparse import ArgumentParser
from pathlib import Path
from struct import unpack_from


def fnv(data):
    h = 0x811C9DC5
    for b in data:
        h = ((h ^ b) * 0x1000193) & 0xFFFFFFFF
    return h


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    src = args.source.read_bytes()
    if len(src) != 131072 or src[:4] != b'TAKA':
        raise ValueError('Expected a 128 KiB BLVJ battery')
    row = src[0x1C800:0x1C900]
    payload = row[4:140]
    if (row[:4] != b'DQM\x02' or row[144:] != b'\xff'*112
            or unpack_from('<I', row, 140)[0] != fnv(payload)):
        raise ValueError('Expected the verified pending quest fixture')
    args.output.mkdir()

    def sector(tag):
        result = []
        for n in range(16):
            block = bytes([n])+payload[1:]
            result.append(tag+block+fnv(block).to_bytes(4, 'little')+b'\xff'*112)
        return b''.join(result)

    def save(name, value):
        with (args.output / (name+'.sav')).open('xb') as f:
            f.write(src[:0x1D000]+value+src[0x1E000:])

    live = sector(b'DQS1')
    dead = sector(b'\x00QS1')
    save('live', live)
    save('dead', dead)
    save('mixed', live[:256]+dead[256:])
    save('torn', b'\xff'+dead[1:])
    bad = bytearray(dead)
    bad[140] ^= 1
    save('corrupt', bad)
    save('unknown', bytes(range(256))*16)


if __name__ == '__main__':
    main()
