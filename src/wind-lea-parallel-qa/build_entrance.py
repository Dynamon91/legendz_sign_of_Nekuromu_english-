#!/usr/bin/env python3
"""Use the verified returning Doll in the Auto-Quest entrance as well."""
import argparse
from hashlib import sha256
from pathlib import Path
from struct import pack
from keystone import Ks, KS_ARCH_ARM, KS_MODE_THUMB

BASE="74048f07f41e3970dbf2636da3e3712f85b7a88ae69afbd60de1f6c90e6fa5e9"
SITE=0x080e8692
HELPER=0x09435001
THUNK=0x08126f28
STOCK=bytes.fromhex("002310f080f80004010c08040014")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    data=bytearray(a.source.read_bytes())
    if sha256(data).hexdigest()!=BASE:
        raise ValueError("Expected the pinned Wind Lea post-reward ROM.")
    i=SITE-0x08000000
    ks=Ks(KS_ARCH_ARM,KS_MODE_THUMB)
    patch=bytes(ks.asm(f"ldr r3, [pc, #8]; bl {THUNK:#x}; b {SITE+14:#x}; nop",SITE)[0])
    patch+=pack("<I",HELPER)
    if len(patch)!=len(STOCK) or data[i:i+len(patch)]!=STOCK:
        raise ValueError("Unexpected native entrance transition.")
    data[i:i+len(patch)]=patch
    with a.output.open("xb") as f:
        f.write(data)
    print(sha256(data).hexdigest())

if __name__=="__main__":
    main()
