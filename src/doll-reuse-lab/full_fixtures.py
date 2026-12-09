"""Generate disposable full-store cases from the known pending mGBA battery."""
from argparse import ArgumentParser
from pathlib import Path
from struct import unpack_from


def fnv(data):
    h = 0x811C9DC5
    for b in data:
        h = ((h ^ b) * 0x01000193) & 0xFFFFFFFF
    return h


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('output', type=Path)
    a = p.parse_args()
    src = a.source.read_bytes()
    record = src[0x1C800:0x1C900]
    if (len(src) != 131072 or src[:4] != b'TAKA'
            or record[:4] != b'DQM\x02'
            or unpack_from('<I', record, 140)[0] != fnv(record[4:140])
            or src[:65536].count(record[4:12]) < 2):
        raise ValueError('Expected the verified two-record Windhome test battery')
    a.output.mkdir()

    def sector(n, pinned=False):
        keys = [(n*16+x+1).to_bytes(4, 'little')
                + (0x32450000+n*16+x+100).to_bytes(4, 'little') for x in range(16)]
        assert all(k not in src[:65536] for k in keys)
        if pinned:
            keys[0] = record[4:12]
        result = []
        for k in keys:
            v = k + record[12:140]
            result.append(b'DQS1'+v+fnv(v).to_bytes(4, 'little')+b'\xff'*112)
        return b''.join(result)

    def save(name, first, second, *, extra=None):
        d = bytearray(src[:0x1D000]+first+second+src[0x1F000:])
        if extra is not None:
            pos, key = extra
            assert d[pos:pos+len(key)] == b'\xff'*len(key)
            d[pos:pos+len(key)] = key
        with (a.output/(name+'.sav')).open('xb') as f:
            f.write(d)

    d, e = sector(1), sector(2)
    dp, ep = sector(1, True), sector(2, True)
    damaged = bytearray(d)
    damaged[140] ^= 1
    save('full-free', d, e)
    save('first-pinned', dp, e)
    save('both-pinned', dp, ep)
    save('partial-unknown', dp, bytes(range(256))+b'\xff'*(4096-256))
    save('damaged', damaged, ep)
    save('open-second', dp, b'\xff'*4096)
    save('upper-pinned', dp, e, extra=(0x1F003, e[4:12]))
    save('upper-middle', dp, e, extra=(0x18003, e[4:12]))


if __name__ == '__main__':
    main()
