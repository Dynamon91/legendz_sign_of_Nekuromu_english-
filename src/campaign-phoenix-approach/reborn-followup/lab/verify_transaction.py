#!/usr/bin/env python3
"""Check battery pairs from a read-only emulator cut and stock reboots."""
import argparse
from hashlib import sha256
from pathlib import Path

def read(path):
    b=path.read_bytes()
    assert len(b)==131072,path
    return b

def link(path):
    r=path.read_bytes()
    assert len(r)==262144,path
    return r[0x3fbc0:0x3fc40]

def slot(b):
    pos=0x1e000
    row=b[pos:pos+256]
    assert row[:4]==b"DQU1"
    h=0x811c9dc5
    for v in row[4:152]:
        h=((h^v)*0x01000193)&0xffffffff
    assert row[152:156]==h.to_bytes(4,"little")
    assert row[156:]==b"\xff"*100
    return row[24:152]

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("output_directory",type=Path)
    a=p.parse_args().output_directory
    orig=read(a/"base/in.sav")
    assert sha256(orig).hexdigest()=="8360fb829748fc7adb131d12d834d4e8a80a254f64aa94fa8adbb96916fd87b7"
    complete=read(a/"stage-disk/output.sav")
    assert complete[:65536]!=orig[:65536]
    assert complete[65536:0x1e000]==orig[65536:0x1e000]
    updated=slot(complete)
    native=(a/"stage-disk/settled.ram").read_bytes()
    assert updated==native[0x361f0:0x36270]==native[0x3fbc0:0x3fc40]
    assert updated==link(a/"disk-link/reopened.ram")
    again=read(a/"field-save/out.sav")
    assert again[65536:]==complete[65536:]
    assert updated==link(a/"reopen-resaved/reopened.ram")
    cut=read(a/"opcut/before-native-erase.sav")
    assert slot(cut)!=orig[0x1d410:0x1d490]
    assert cut[:0x1e000]==orig[:0x1e000]
    assert cut==read(a/"opcut-cold/in.sav")
    assert link(a/"opcut-cold/reopened.ram")==orig[0x1d410:0x1d490]
    print("Native Reborn, cold link, later field Save and operation-boundary rollback verified.")
