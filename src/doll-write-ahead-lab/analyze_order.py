"""Summarize exact 128-byte returned Doll candidates at saves' flash boundaries."""
from pathlib import Path
from argparse import ArgumentParser
from struct import unpack_from
import hashlib

p = ArgumentParser(description=__doc__)
p.add_argument("trace", type=Path)
p.add_argument("settled", type=Path)
args = p.parse_args()
s = args.settled.read_bytes()
assert s[0x1e000:0x1e004] == b"DQS1"
payload = s[0x1e00c:0x1e08c]
key = s[0x1e004:0x1e00c]
print("Reference key",key.hex(),"Doll SHA256",hashlib.sha256(payload).hexdigest())
for row in (args.trace/"trace.log").read_text().splitlines():
    if not row.startswith("Checkpoint "):
        continue
    stem = row.split()[1]
    ram = (args.trace/f"{stem}.ram").read_bytes()
    b = (args.trace/f"{stem}.sav").read_bytes()
    iw = (args.trace/f"{stem}.iwram").read_bytes()
    offsets = []
    for base, mem in [(0x02000000,ram),(0x03000000,iw)]:
        k = mem.find(payload)
        while k >= 0:
            offsets.append(f"{base+k:#010x}")
            k = mem.find(payload,k+1)
    print(row)
    for pos in (0x361f0,0x3fbc0):
        v = ram[pos:pos+128]
        print(f"  {0x02000000+pos:#010x}: {sum(a==b for a,b in zip(v,payload))}/128 matching")
    print("  Exact copies", ", ".join(offsets) or "none",
          "XP",unpack_from("<I",ram,0x389d0)[0],
          "campaign already saved",b[:65536]==s[:65536])
