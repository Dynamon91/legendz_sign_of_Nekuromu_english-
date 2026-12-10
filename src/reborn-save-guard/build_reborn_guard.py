#!/usr/bin/env python3
"""Stage Reborn's Doll before the original campaign write can begin."""
import argparse
from hashlib import sha256
from pathlib import Path
from keystone import Ks, KS_ARCH_ARM, KS_MODE_ARM
from recovery_bitmap import bitmap

BASE = "cc86f16f0930fb069a122c11d94a912486b4f5ea050a740cb19b956469e40f7c"
ROM = 0x08000000
HOOK, GUARD, NOTICE, PAGES = 0x0980240c, 0x09432000, 0x09450000, 0x09451000


def build(src):
    if sha256(src).hexdigest() != BASE:
        raise ValueError("Expected the pinned six-page starter lab ROM.")
    out=bytearray(src)
    cpu=Ks(KS_ARCH_ARM,KS_MODE_ARM)
    location=Path(__file__).resolve().parent
    blocks=(
        (GUARD, bytes(cpu.asm((location/"guard.s").read_text(),addr=GUARD)[0])),
        (NOTICE,bytes(cpu.asm((location/"recovery_reborn.s").read_text(),addr=NOTICE)[0])),
        (PAGES,bitmap(False)+bitmap(True)),
    )
    for where,payload in blocks:
        off=where-ROM
        assert src[off:off+len(payload)] == b"\xff"*len(payload)
        out[off:off+len(payload)]=payload
    old=bytes(cpu.asm("b 0x09802bc4",addr=HOOK)[0])
    off=HOOK-ROM
    assert src[off:off+4]==old
    out[off:off+4]=bytes(cpu.asm(f"b {GUARD:#x}",addr=HOOK)[0])
    return out


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open("xb") as f:
        f.write(patched)
    print(sha256(patched).hexdigest())
