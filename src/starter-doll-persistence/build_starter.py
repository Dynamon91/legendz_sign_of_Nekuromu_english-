#!/usr/bin/env python3
"""Build a guarded starter Doll checkpoint on the exact diary lab ROM."""
import argparse
from hashlib import sha256
from pathlib import Path
from keystone import Ks, KS_ARCH_ARM, KS_MODE_ARM

BASES = ("16a6d4f72e696e4f3970145151ab488fde40b08c08ecc650d3a8790fbe3e8c2a",
         "ecfafe8a61197ba1a94d524cb34320caa33ac95eb993086497443f7920fe6359")
ROM = 0x08000000
ORG = 0x09430000
HOOKS = ((0x09802400, "020000ea", ORG),
         (0x09802404, "1b0000ea", ORG+4),
         (0x09802948, "00482de9", ORG+8),
         (0x09802ad0, "f04d2de9", ORG+12))


def build(data):
    if sha256(data).hexdigest() not in BASES:
        raise ValueError("Expected the pinned Wind Lea diary lab")
    cpu = Ks(KS_ARCH_ARM, KS_MODE_ARM)
    source = Path(__file__).with_name("starter.s").read_text()
    blob = bytes(cpu.asm(source, addr=ORG)[0])
    out = bytearray(data)
    pos = ORG-ROM
    assert len(blob) < 0x2000 and data[pos:pos+len(blob)] == b"\xff"*len(blob)
    out[pos:pos+len(blob)] = blob
    for where, old, target in HOOKS:
        pos = where-ROM
        assert data[pos:pos+4].hex() == old, (hex(where),data[pos:pos+4].hex())
        out[pos:pos+4] = bytes(cpu.asm(f"b {target:#x}", addr=where)[0])
    return out


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("output", type=Path)
    a = p.parse_args()
    patched = build(a.source.read_bytes())
    with a.output.open("xb") as f:
        f.write(patched)
    print(sha256(patched).hexdigest())
