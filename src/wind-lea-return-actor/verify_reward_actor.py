#!/usr/bin/env python3
"""Verify the cold Wind Lea fixture outcomes and scoped Doll-journal changes."""
from pathlib import Path
from struct import unpack_from
import re

def read(path):
    return Path(path).read_bytes()

def ram(path):
    return read(path)[0x21000:0x61000]

def word(data, offset):
    return unpack_from("<H",data,offset)[0]

def fnv(data):
    h=2166136261
    for v in data:
        h=((h^v)*16777619)&0xffffffff
    return h

def valid_dqt(data,k):
    assert data[k:k+4]==b"DQT1"
    assert unpack_from("<I",data,k+144)[0]==fnv(data[k+4:k+144])
    return data[k+16:k+144]

def compare(base, candidate,k):
    assert base[:k]==candidate[:k] and base[k+148:]==candidate[k+148:]
    a,b=valid_dqt(base,k),valid_dqt(candidate,k)
    assert base[k:k+16]==candidate[k:k+16]
    for i,(l,r) in enumerate(zip(a,b)):
        if l==r:
            continue
        if i==0x38:
            assert (l^r)&0xf==0
        else:
            assert i in (*range(8,16),126,127)
    return b

def actor(path):
    m=re.findall(r"^\d+ 080af77c ([0-9a-f]{8}) .*?LR 080e879f",Path(path).read_text(),re.M)
    return [int(v,16) for v in m]

def main():
    for name,species,sprite in (("griffin",3,14),("werewolf",1,10)):
        dqt=compare(read(f"{name}-baseline/end.sav"),read(f"{name}-exit/end.sav"),0x1d200)
        assert read(f"{name}-exit-reopen/end.sav")==read(f"{name}-exit/end.sav")
        for run in ("exit","exit-reopen"):
            mem=ram(f"{name}-{run}/end.state")
            assert word(mem,0x389d0)==55 and word(mem,0x38a20)==species
            assert mem[0x3fbc0:0x3fc40]==dqt
        dqt=compare(read(f"{name}-sky3/end.sav"),read(f"{name}-sky-exit/end.sav"),0x1d200)
        assert actor(f"{name}-sky3/trace.log")==[0xc9]
        assert actor(f"{name}-sky-exit/trace.log")==[sprite]
        mem=read(f"{name}-sky-exit/11375.ram")
        assert word(mem,0x389d0)==56 and word(mem,0x38a20)==species
        assert mem[0x3fbc0:0x3fc40]==dqt
        print(f"{name}: correct native actor, exact campaign data, retained rewards.")
    for name,offset,xp in (("skeleton",0x1d100,55),("starter",0x1e300,71)):
        compare(read(f"{name}-baseline/end.sav"),read(f"{name}-exit/end.sav"),offset)
        assert word(ram(f"{name}-exit/end.state"),0x389d0)==xp
        print(f"{name}: campaign unchanged, {xp} total XP.")
if __name__=="__main__":
    main()
