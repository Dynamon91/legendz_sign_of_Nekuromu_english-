"""Generate a checksum-valid conflicting stage for a disposable same-time retry."""
import sys
from pathlib import Path
src,dst=map(Path,sys.argv[1:])
s=bytearray(src.read_bytes())
o=0x1e000
assert s[o:o+4]==b"DQT1"
s[o+32] ^= 1
val=0x811c9dc5
for b in s[o+4:o+144]:
    val=((val^b)*0x1000193)&0xffffffff
s[o+144:o+148]=val.to_bytes(4,"little")
with dst.open("xb") as f:
    f.write(s)
