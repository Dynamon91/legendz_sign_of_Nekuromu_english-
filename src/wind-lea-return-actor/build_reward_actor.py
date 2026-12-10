#!/usr/bin/env python3
"""Use the native Auto-Quest diary actor in its matching cutscene."""
import argparse
from hashlib import sha256
from pathlib import Path
from struct import pack
from keystone import Ks, KS_ARCH_ARM, KS_MODE_THUMB

BASE="b47cc510960fc5c2916eb3e026a5d70377c1f20633cb2d1ed1146717295fd0a7"
ROM=0x08000000
ACTOR=0x09435000
THUNK=0x08126f28
HOOKS=((0x080e878a,"002310f004f80004010c08040014"),)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    data=bytearray(a.source.read_bytes())
    if sha256(data).hexdigest()!=BASE:
        raise ValueError("Expected the pinned Wind Lea diary build.")
    ks=Ks(KS_ARCH_ARM,KS_MODE_THUMB)

    def put(addr,expect,new):
        i=addr-ROM
        if data[i:i+len(expect)]!=expect or len(new)!=len(expect):
            raise ValueError(f"Unexpected bytes or hook size at {addr:#x}")
        data[i:i+len(new)]=new

    def asm(source,addr):
        return bytes(ks.asm(source,addr)[0])

    if data[THUNK-ROM:THUNK-ROM+2]!=b"\x18\x47":
        raise ValueError("Missing stock bx r3 interwork thunk.")
    code=asm(Path(__file__).with_name("reward_actor.s").read_text(),ACTOR)
    put(ACTOR,b"\xff"*len(code),code)
    for site,expected in HOOKS:
        # Original sign extension is in the helper. The stock movs r1,#0
        # and call to the actor renderer follow this 14-byte replacement.
        patch=asm(f"ldr r3, [pc, #8]; bl {THUNK:#x}; b {site+14:#x}; nop",site)
        put(site,bytes.fromhex(expected),patch+pack("<I",ACTOR|1))

    with a.output.open("xb") as f:
        f.write(data)
    print(sha256(data).hexdigest())

if __name__=="__main__":
    main()
