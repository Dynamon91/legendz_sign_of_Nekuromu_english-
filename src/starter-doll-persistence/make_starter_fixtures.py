#!/usr/bin/env python3
"""Make disposable negative-control cartridges; never overwrites a save."""
import argparse
from pathlib import Path


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("field_lower",type=Path)
    p.add_argument("reborn_battery",type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    lower, battery = a.field_lower.read_bytes(), a.reborn_battery.read_bytes()
    assert len(lower)==0x10000 and len(battery)==0x20000
    src = lower + battery[0x10000:]
    rows = [o for o in range(0x1d000,0x1f000,256) if src[o:o+4] == b"DQR1"]
    assert len(rows)==1
    off=rows[0]
    assert src[off+256:off+512]==b"\xff"*256
    a.output.mkdir()
    for variant in ("good", "wrong-id", "wrong-owner", "invalid", "tombstone", "duplicate"):
        d=bytearray(src)
        if variant=="duplicate":
            d[off+256:off+512]=d[off:off+256]
        elif variant=="tombstone":
            d[off]=0
        elif variant=="invalid":
            d[off+164]^=1
        elif variant in ("wrong-id","wrong-owner"):
            d[off+(22 if variant=="wrong-id" else 24)]^=1
            h=0x811c9dc5
            for x in d[off+4:off+164]:
                h=((h^x)*0x1000193)&0xffffffff
            d[off+164:off+168]=h.to_bytes(4,"little")
        with (a.output/f"{variant}.sav").open("xb") as f:
            f.write(d)


if __name__=="__main__":
    main()
