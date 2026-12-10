#!/usr/bin/env python3
"""Add a known, unrelated Hexadragon record to a disposable Skeleton fixture."""
from argparse import ArgumentParser
from pathlib import Path

p=ArgumentParser(description=__doc__)
p.add_argument("skeleton",type=Path)
p.add_argument("hexadragon",type=Path)
p.add_argument("output",type=Path)
a=p.parse_args()
skel,hexa=[x.read_bytes() for x in (a.skeleton,a.hexadragon)]
assert len(skel)==len(hexa)==0x20000
assert skel[0x1d000:0x1d004]==hexa[0x1d000:0x1d004]==b"DQR1"
assert skel[0x1e000:0x1e100]==b"\xff"*256
assert skel[0x1d024:0x1d0a4]!=hexa[0x1d024:0x1d0a4]
with a.output.open("xb") as f:
    f.write(skel[:0x1e000]+hexa[0x1d000:0x1d100]+skel[0x1e100:])
