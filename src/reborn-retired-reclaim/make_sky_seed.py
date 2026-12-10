#!/usr/bin/env python3
"""Make a full SkyEmu interruption case with an unrelated live Doll."""
import argparse
from pathlib import Path

p=argparse.ArgumentParser(description=__doc__)
p.add_argument("sky_reset",type=Path)
p.add_argument("full",type=Path)
p.add_argument("mgba_hatch",type=Path)
p.add_argument("output",type=Path)
a=p.parse_args()
old, full, hatched = [q.read_bytes() for q in (a.sky_reset,a.full,a.mgba_hatch)]
assert len(old)==len(full)==len(hatched)==0x20000
start, end = 0x1d000, 0x1f000
o,=[i for i in range(start,end,256) if hatched[i:i+4]==b"DQR1"]
content=old[:start]+hatched[o:o+256]+full[start+256:end]+old[end:]
with a.output.open("xb") as f:
    f.write(content)
