"""Verify the timestamp-bound staging fixture and its cold-restored Doll."""
from argparse import ArgumentParser
from pathlib import Path
from struct import unpack_from

p=ArgumentParser(description=__doc__)
p.add_argument("work",type=Path)
p.add_argument("baseline",type=Path,help="Prior authenticated fixed-clock return")
a=p.parse_args()
root=a.work
base=a.baseline.read_bytes()

def read(name, size):
    b=(root/name).read_bytes()
    assert len(b)==size, name
    return b

def battery(name):
    return read(name,0x20000)

def ram(name):
    return read(name,0x40000)

def record(b,pos):
    r=b[pos:pos+256]
    assert r[:4]==b"DQT1" and r[148:]==b"\xff"*108
    val=0x811c9dc5
    for ch in r[4:144]:
        val=((val^ch)*0x1000193)&0xffffffff
    assert unpack_from("<I",r,144)[0]==val
    return r[4:16],r[16:144]

returned=battery("run/returned.sav")
gap=battery("run/before-native-doll-write.sav")
early=battery("run/native-erase-00000.sav")
pending=battery("run/before-reclaim.sav")
assert returned==gap==battery("gap/cold.sav")
assert returned[:0x1e000]==base[:0x1e000] and returned[0x1f000:]==base[0x1f000:]
assert early[:0x1e000]==pending[:0x1e000] and early[0x1e000:]==returned[0x1e000:]
k0,d0=record(returned,0x1e000)
assert d0==base[0x1e00c:0x1e08c]
assert ram("gap/cold-11.ram")[0x3fbc0:0x3fc40]==d0
assert battery("prefix/returned.sav")==returned
print("Original gap restored; exact unsigned stage resumed to the same committed battery.")

later=battery("late/returned.sav")
k1,d1=record(later,0x1e100)
assert record(later,0x1e000)==(k0,d0)
assert k1[:8]==k0[:8] and k1[8:]!=k0[8:] and d1!=d0
assert later[0x4460:0x4464]==k1[8:] and returned[0x4460:0x4464]==k0[8:]
for name in ("late/returned.ram","late-cold/cold-11.ram"):
    r=ram(name)
    assert r[0x3874c:0x38758]==k1
    assert unpack_from("<I",r,0x389d0)[0]==2921
    assert r[0x3fbc0:0x3fc40]==d1
assert battery("late-cold/cold.sav")==later
print(f"Delayed retry uses the actual later Doll ({k0[8:].hex()} -> {k1[8:].hex()}); no repeat reward.")
assert battery("conflict.sav")==battery("conflict/returned.sav")
assert "pc=09802c0c" in (root/"conflict/trace.log").read_text().split("frame=12550")[-1]
print("A different payload with the same timestamp stopped before campaign save.")

reset=battery("reset/reset.sav")
assert reset[:0x1b000]==returned[:0x1b000] and reset[0x1b000:0x1d000]==b"\xff"*8192
expected=bytearray(returned[0x1d000:])
for o in range(0,0x1100,0x100):
    expected[o]=0
assert reset[0x1d000:]==expected
assert battery("reset-cold/cold.sav")==reset
assert ram("reset-cold/cold-06.ram")[0x3fbc0:0x3fc40]==b"\xff"*128
print("Reset tombstoned both formats; campaign preserved and old Doll rejected.")
