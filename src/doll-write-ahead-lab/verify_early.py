"""Verify write-ahead ordering and demonstrate the unresolved retry hazards."""
from argparse import ArgumentParser
from pathlib import Path
from struct import unpack_from

p = ArgumentParser(description=__doc__)
p.add_argument("work", type=Path)
p.add_argument("first", type=Path)
p.add_argument("reference", type=Path)
a = p.parse_args()
root = a.work
first, reference = a.first.read_bytes(), a.reference.read_bytes()
assert len(first) == len(reference) == 0x20000
pending = first[0x1c90c:0x1c98c]
settled = reference[0x1e00c:0x1e08c]
assert pending != settled

def data(name):
    return (root/name).read_bytes()

def ram(name):
    r = data(name)
    assert len(r) == 0x40000
    return r

def xp(name):
    return unpack_from("<I",ram(name),0x389d0)[0]

def doll(name):
    return ram(name)[0x3fbc0:0x3fc40]

def byte_range(name):
    b = data(name)
    assert len(b) == 0x20000
    return b

assert ram("order/native-erase-00000.ram")[0x361f0:0x36270] == settled
assert doll("order/native-erase-00000.ram") != settled
assert byte_range("early-proof/before-reclaim.sav") == first
assert byte_range("early-proof/before-publish.sav")[:0x10000] == first[:0x10000]
first_erase = byte_range("early-proof/native-erase-00000.sav")
assert first_erase[:0x1e000] == first[:0x1e000]
assert first_erase[0x1e000:] == reference[0x1e000:]
gap = byte_range("early-proof/before-native-doll-write.sav")
assert gap == reference == byte_range("early-proof/final.sav")
assert xp("pending/cold-00.ram") == xp("native-mid/cold-00.ram") == 2745
assert doll("pending/cold-06.ram") == doll("native-mid/cold-06.ram") == pending
assert byte_range("pending/cold.sav") == first_erase
assert byte_range("native-mid/cold.sav") == byte_range("early-proof/native-erase-02000.sav")
assert byte_range("gap-cold/cold.sav") == byte_range("final-cold/cold.sav") == reference
assert xp("gap-cold/cold-11.ram") == xp("final-cold/cold-11.ram") == 2921
assert doll("gap-cold/cold-11.ram") == doll("final-cold/cold-11.ram") == settled
assert byte_range("retry-same/returned.sav") == reference
print("The settled Doll is durable before the native erase; both old and new campaign states reboot.")
fresh = doll("retry-later/returned.ram")
assert fresh != settled
assert xp("retry-later/returned.ram") == 2921
assert byte_range("retry-later/returned.sav")[0x1e000:] == reference[0x1e000:]
assert doll("later-cold/cold-11.ram") == settled
assert byte_range("later-cold/cold.sav") == byte_range("retry-later/returned.sav")
print("Open hazard: a later retry can save different Doll bytes under the same quest key.")
incomplete = byte_range("retry-incomplete/returned.sav")
assert incomplete[0x1e000:0x1e004] == b"\xffQS1"
assert xp("retry-incomplete/returned.ram") == 2921
print("Open hazard: an interrupted staging write can block the same sector on retry.")
