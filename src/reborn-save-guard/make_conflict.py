#!/usr/bin/env python3
"""Build a test-only key collision whose different payload validates."""
import argparse
from pathlib import Path

p=argparse.ArgumentParser(description=__doc__)
p.add_argument("source",type=Path)
p.add_argument("output",type=Path)
a=p.parse_args()
data=bytearray(a.source.read_bytes())
assert len(data)==0x20000
rows=[o for o in range(0x1d000,0x1f000,256) if data[o:o+4]==b"DQR1"]
o,=rows
data[o+70]^=1
h=0x811c9dc5
for b in data[o+4:o+164]:
    h=((h^b)*0x1000193)&0xffffffff
data[o+164:o+168]=h.to_bytes(4,"little")
with a.output.open("xb") as f:
    f.write(data)
