#!/usr/bin/env python3
"""Make a test-only mGBA snapshot to compare 99 and 100 coins before Reborn."""
import argparse
from pathlib import Path
import struct
p=argparse.ArgumentParser(description=__doc__)
p.add_argument("ready",type=Path)
p.add_argument("result",type=Path)
a=p.parse_args()
data=bytearray(a.ready.read_bytes())
offset=0x21000+0x363d4
assert len(data)==462912 and struct.unpack_from("<I",data,offset)[0]==100
struct.pack_into("<I",data,offset,99)
with a.result.open("xb") as f:f.write(data)
