#!/usr/bin/env python3
"""Fill only the two journal sectors of a disposable 128 KiB battery."""
import argparse
from pathlib import Path
from struct import pack


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("reset_seed",type=Path)
    p.add_argument("starter_battery",type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    save=bytearray(a.reset_seed.read_bytes())
    starter=a.starter_battery.read_bytes()
    assert len(save)==len(starter)==0x20000
    rows=[o for o in range(0x1d000,0x1f000,256) if starter[o:o+4]==b"DQR1"]
    assert len(rows)==1
    o=rows[0]
    payload=starter[o+36:o+164]
    for o in range(0x1d000,0x1f000,256):
        body=pack("<2I",o,o+999)+payload
        h=0x811c9dc5
        for v in body:
            h=((h^v)*0x1000193)&0xffffffff
        record=b"\x00QS1"+body+pack("<I",h)
        save[o:o+256]=record+b"\xff"*(256-len(record))
    with a.output.open("xb") as f:
        f.write(save)


if __name__=="__main__":
    main()
