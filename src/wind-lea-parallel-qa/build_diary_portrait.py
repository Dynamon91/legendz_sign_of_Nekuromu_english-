#!/usr/bin/env python3
"""Hide only the incorrect dynamic Hexadragon portrait in a verified return."""
import argparse
from hashlib import sha256
from pathlib import Path
from struct import pack
from keystone import Ks, KS_ARCH_ARM, KS_MODE_THUMB

SITE=0x080e4de2
HELPER=0x09435200
THUNK=0x08126f28
STOCK=bytes.fromhex("2004001404490623c95e00229823c8f71aff")
BASES=("d67f7221c380c5cf247678b7d506054d17c0f924bd67b145f0ca2ed8460677d8",
       "6723c091b0dccf12a149bcaf0a60297e586245fc4c126df5fe03866881d62088")

def build(src):
    if sha256(src).hexdigest() not in BASES:
        raise ValueError("Expected the pinned Wind Lea entrance lab.")
    d=bytearray(src)
    ks=Ks(KS_ARCH_ARM,KS_MODE_THUMB)
    def asm(code,addr):
        return bytes(ks.asm(code,addr)[0])
    def put(addr,original,fixed):
        r=addr-0x08000000
        if d[r:r+len(original)]!=original or len(original)!=len(fixed):
            raise ValueError(f"Unexpected data at {addr:#x}")
        d[r:r+len(fixed)]=fixed
    code=asm(Path(__file__).with_name("diary_portrait.s").read_text(),HELPER)
    put(HELPER,b"\xff"*len(code),code)
    if d[THUNK-0x8000000:THUNK-0x8000000+2]!=b"\x18\x47":
        raise ValueError("Missing stock bx r3 interwork thunk.")
    cmd=(f"mov r0, r4; ldr r3, [pc, #8]; bl {THUNK:#x}; "
         f"b {SITE+18:#x}; nop; nop")
    put(SITE,STOCK,asm(cmd,SITE)+pack("<I",HELPER|1))
    return d

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path);p.add_argument("output",type=Path)
    a=p.parse_args()
    data=build(a.source.read_bytes())
    with a.output.open("xb") as f:f.write(data)
    print(sha256(data).hexdigest())
