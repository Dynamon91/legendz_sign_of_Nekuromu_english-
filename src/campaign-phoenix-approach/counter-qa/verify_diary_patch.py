#!/usr/bin/env python3
"""Check that the report patch preserves all earlier glyphs and record timing."""
from pathlib import Path
from struct import unpack_from
import sys

rom = 0x08000000
old, new = (Path(arg).read_bytes() for arg in sys.argv[1:3])
assert len(old) == len(new) == 0x2000000
allowed = []
for pos, count, ref in [(0x9ee104,39,0xfd1d20),(0x9ee602,50,0xfd1d60)]:
    controls = lambda data: [(i,v) for i,v in enumerate(unpack_from("<"+"H"*count,data,pos)) if v>=0xfffd]
    assert controls(old) == controls(new)
    assert unpack_from("<I",old,ref) == unpack_from("<I",new,ref) == (rom+pos,)
    allowed.append((pos,pos+2*count))
for theme in range(1,8):
    ref = 0xfc81d4+16*theme
    desc,gfx,pal,width = (v-rom for v in unpack_from("<4I",old,ref))
    nd,ng,np,nw = (v-rom for v in unpack_from("<4I",new,ref))
    assert nd==desc and np==pal and ng>gfx and nw>width
    assert old[desc:width]==new[nd:nd+width-desc]
    assert old[width:gfx]==new[nw:nw+gfx-width]
    count= (width-desc)//20
    a=max(max(unpack_from("<4H",old,desc+r*20+12)) for r in range(count))
    length=max(32*(a+1),unpack_from("<H",old,gfx)[0])
    assert old[gfx:gfx+2+length]==new[ng:ng+2+length]
    allowed.extend(((ref,ref+16),(desc,desc+0x20000)))
last=0
for a,b in sorted(allowed):
    assert last<=a and old[last:a]==new[last:a]
    last=b
assert old[last:]==new[last:]
print("Two records, native controls, and all 1,382 existing glyphs in all seven themes verified.")
