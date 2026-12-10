#!/usr/bin/env python3
"""Bind a first-slot Reborn checkpoint to its native species."""
import argparse
from hashlib import sha256
from pathlib import Path
from keystone import Ks, KS_ARCH_ARM, KS_MODE_ARM

BASE="1b69ea5712f4853a9df1b85368e953cff94f6c02ea361e3b692526c3519677d2"
ROM=0x08000000
HOOK=0x094301c4
ORG=0x09434000

def build(src):
    if sha256(src).hexdigest()!=BASE:
        raise ValueError("Expected the pinned Skeleton cycle lab.")
    cpu=Ks(KS_ARCH_ARM,KS_MODE_ARM)
    asm=Path(__file__).with_name("species_key.s").read_text()
    code=bytes(cpu.asm(asm,addr=ORG)[0])
    out=bytearray(src)
    o=ORG-ROM
    h=HOOK-ROM
    assert len(code)<0x1000 and src[o:o+len(code)]==b"\xff"*len(code)
    # First instruction is the old literal-load. The source hash also
    # pins every call site and the rest of the original routine.
    assert src[h+2:h+4]==b"\x9f\xe5"
    branch=bytes(cpu.asm(f"b {ORG:#x}",addr=HOOK)[0])
    w=int.from_bytes(branch,"little")
    assert w>>24==0xea and HOOK+8+((w&0xffffff)<<2)==ORG
    out[h:h+4]=branch
    out[o:o+len(code)]=code
    return out

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open("xb") as f:f.write(patched)
    print(sha256(patched).hexdigest())
