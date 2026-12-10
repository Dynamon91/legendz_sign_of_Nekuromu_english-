#!/usr/bin/env python3
"""Check a reproduced key collision, paid-profile rules, and two cold paths."""
from pathlib import Path
import struct

EWRAM=0x21000
LINK=0x3fbc0
J=0x1d100
D=0x1e000

def get(p):
    return Path(p).read_bytes()

def ram(p):
    return get(p)[EWRAM:EWRAM+0x40000]

def u16(b,o):
    return struct.unpack_from("<H",b,o)[0]

def words(b,o):
    return struct.unpack_from("<4I",b,o)

def xp(r):
    return u16(r,0x389d0)

def main():
    old_g,old_w=(get(n+"/end.sav") for n in ("griffin","werewolf"))
    assert old_g[J+4:J+36]==old_w[J+4:J+36]
    assert old_g[J+36:J+164]!=old_w[J+36:J+164]
    raw=ram("cold-legacy-wrong/3155.state")
    assert raw[LINK:LINK+128]==old_w[J+36:J+164]
    assert words(ram("below-final.state"),0x3e400)==(3,99,100,2)
    assert u16(ram("below-final.state"),0x363d4)==99

    fresh=get("hexa-regression/end.sav")
    assert fresh[0x1d000:0x1d004]==b"DQR1"
    assert u16(fresh,0x1d014)==0x8000
    assert u16(ram("hexa-regression/27850.state"),0x38a20)==0
    skel=get("skeleton-regression/end.sav")
    assert u16(skel,0x1d014)==0x8006
    assert skel==get("skeleton-regression-cold/end.sav")
    sr=ram("skeleton-regression-cold/3155.state")
    assert u16(sr,0x38a20)==6 and sr[LINK:LINK+128]==skel[0x1d024:0x1d0a4]

    for d,kind,selector in (("griffin",3,2),("werewolf",1,3)):
        safe=get(d+"-english/end.sav")
        slot=ram(d+"-english/end.state")
        assert safe[J:J+4]==b"DQR1" and u16(safe,J+20)==0x8000+kind
        assert u16(slot,0x38a20)==kind and u16(slot,0x363d4)==100
        assert safe[J+36:J+164]==slot[LINK:LINK+128]
        assert words(ram(d+"-english/check-3150.state"),0x3e400)==(
            selector,100,100 if d=="werewolf" else 0,1)
        m="new-mixed-"+d
        mix=get("cases/"+m+".sav")
        assert mix[D:D+4]==b"DQR1" and u16(mix,D+20)!=u16(mix,J+20)
        assert get("cold-"+m+"/end.sav")==get("sky-"+m+"/end.sav")==mix
        assert ram("cold-"+m+"/3155.state")[LINK:LINK+128]==safe[J+36:J+164]
        assert get("sky-"+m+"/linked.ram")[LINK:LINK+128]==safe[J+36:J+164]

        depart=get(d+"-depart/end.sav")
        assert depart[0x1b000:0x1b004]==b"DQM\x02"
        result=get(d+"-return/end.sav")
        assert result==get(d+"-restored/end.sav")
        assert result[J+256:J+260]==b"DQT1"
        after=ram(d+"-return/end.state")
        restored=ram(d+"-restored/3155.state")
        assert xp(after)>0 and xp(after)==xp(restored)
        assert u16(after,0x38a20)==u16(restored,0x38a20)==kind
        assert after[LINK:LINK+128]==restored[LINK:LINK+128]==result[J+272:J+400]
        print(f"{d}: species {kind}, {xp(after)} XP retained across cold return and reopen.")

    for d in ("legacy-wrong","new-wrong","new-legacy-only"):
        assert get("cold-"+d+"/end.sav")==get("cases/"+d+".sav")
    for d in ("new-wrong","new-legacy-only"):
        assert ram("cold-"+d+"/3155.state")[LINK:LINK+128]==b"\xff"*128
    print("Different species and ambiguous older keys were refused without writing.")

if __name__=="__main__":
    main()
