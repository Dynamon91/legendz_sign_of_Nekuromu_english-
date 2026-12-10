"""Generate disposable migration fixtures; do not publish their bytes."""
import argparse
from pathlib import Path
import struct
from migrate_reborn import fnv

p=argparse.ArgumentParser(description=__doc__)
p.add_argument("fixtures",type=Path)
p.add_argument("output",type=Path)
a=p.parse_args()
a.output.mkdir(exist_ok=True)
def source(n):
    return bytearray((a.fixtures/(n+".sav")).read_bytes())
def put(n,x):
    (a.output/(n+".sav")).write_bytes(x)
def resign(s,o):
    struct.pack_into("<I",s,o+164,fnv(s[o+4:o+164]))
def revert(s,o):
    assert s[o:o+4]==b"DQR1" and s[o+21]==0x80
    struct.pack_into("<H",s,o+20,1)
    resign(s,o)
def transplant(g,o,row):
    g[o:o+256]=row
    return g
g=source("griffin-first-hatch")
w=source("werewolf-first-hatch")
put("already",g)
revert(g,0x1d100);revert(w,0x1d100)
put("griffin",g);put("werewolf",w)
put("skeleton",source("skeleton-first-hatch"))
put("hexadragon",source("starter-reborn-mgba"))
put("hexadragon-sky",source("starter-reborn-sky"))
s=g.copy();s[0xffff]^=1;put("unverified-campaign",s)
row=bytes(w[0x1d100:0x1d200])
assert row[4:36]==g[0x1d104:0x1d124] and row[36:164]!=g[0x1d124:0x1d1a4]
put("wrong-species",transplant(g.copy(),0x1d100,row))
put("ambiguous",transplant(g.copy(),0x1e000,row))
put("duplicate",transplant(g.copy(),0x1e000,g[0x1d100:0x1d200]))
s=g.copy();s[0x1d124]^=1;put("corrupt",s)
resign(s,0x1d100);put("unknown-resigned",s)
s=g.copy();s[0x1d100]=0;put("retired",s)
s=g.copy();s[0x1d100]=0xff;put("torn",s)
put("active",source("griffin-wind-lea-depart"))
put("short",g[:0x10000])
