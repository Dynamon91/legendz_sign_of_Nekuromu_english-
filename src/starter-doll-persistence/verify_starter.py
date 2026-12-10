#!/usr/bin/env python3
"""Verify the native Reborn→departure→return→reopen chain and reset."""
import argparse
from pathlib import Path
import struct

EWRAM = 0x21000
LINK = 0x3fbc0


def get(path):
    return Path(path).read_bytes()


def ewram(path):
    return get(path)[EWRAM:EWRAM + 0x40000]


def locate(battery, tag, begin, end):
    rows = [o for o in range(begin, end, 256) if battery[o:o+4] == tag]
    assert len(rows) == 1, (tag, rows)
    return rows[0]


def check_fresh(battery, ram, seed):
    assert len(seed) == len(battery) == 131072
    o = locate(battery,b"DQR1",0x1d000,0x1f000)
    assert battery[0x10000:o] == seed[0x10000:o] and battery[o+256:] == seed[o+256:]
    assert seed[o:o+256] == b"\xff"*256
    key = ram[0x389d8:0x389e8]+ram[0x389c8:0x389cc]+ram[0x363c8:0x363d4]
    assert battery[o+4:o+36] == key
    assert battery[o+36:o+164] == ram[LINK:LINK+128]
    h = 0x811c9dc5
    for b in battery[o+4:o+164]:
        h=((h^b)*0x1000193)&0xffffffff
    assert struct.unpack_from("<I",battery,o+164)[0] == h
    assert battery[o+168:o+256] == b"\xff"*88
    return o


def check_reset(src, reset, o):
    expected=bytearray(src)
    expected[o]=0
    assert reset==expected


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("mgba_reset_seed")
    p.add_argument("sky_reset_seed")
    a=p.parse_args()
    fresh=get("native/end.sav")
    slot=check_fresh(fresh,ewram("native/27850.state"),get(a.mgba_reset_seed))
    assert get("reset-cancel/end.sav")==fresh
    check_reset(fresh,get("reset-confirm/end.sav"),slot)
    first, finished=get("real-first/end.sav"),get("return-first/end.sav")
    off=locate(first,b"DQM\x02",0x1b000,0x1d000)
    raw_hatch = fresh[slot+36:slot+164]
    assert first[slot:slot+256] == fresh[slot:slot+256]
    assert ewram("real-first/2535.state")[LINK:LINK+128] == raw_hatch
    # Native departure changes four bytes in the transferred Doll record.
    pending = first[off+12:off+140]
    ret=locate(finished,b"DQT1",0x1d000,0x1f000)
    for d,frame,xp,doll in (
        ("real-first","end",21,pending),
        ("return-first","end",71,finished[ret+16:ret+144]),
        ("restored","3155",71,finished[ret+16:ret+144]),
    ):
        ram=ewram(f"{d}/{frame}.state")
        assert struct.unpack_from("<H",ram,0x389d0)[0]==xp
        assert ram[LINK:LINK+128]==doll
    assert finished==get("restored/end.sav")==get("final-return/end.sav")
    for f in ("good","wrong-id","wrong-owner","invalid","tombstone","duplicate"):
        assert get(f"fixtures/{f}.sav")==get(f"cold-controls/{f}.sav")
        ram=ewram(f"cold-controls/{f}.state")
        expected=fresh[slot+36:slot+164] if f=="good" else b"\xff"*128
        assert ram[LINK:LINK+128]==expected
    sky=get("sky-fresh/28990.sav")
    sky_slot=check_fresh(sky,get("sky-fresh/27850.ram"),get(a.sky_reset_seed))
    assert get("sky-continue/end.sav")==sky
    check_reset(sky,get("sky-reset/reset.sav"),sky_slot)
    sky_field=get("sky-field/first.sav")
    assert locate(sky_field,b"DQM\x02",0x1b000,0x1d000)==0x1b000
    assert sky_field[slot:slot+256]==fresh[slot:slot+256]
    print("Genuine first Auto-Quest: 21 → 71 XP, exact Doll and unchanged cold-reopen battery.")
    print("Reset changed only the starter tag; guard negatives left all bytes unchanged.")
    print("SkyEmu: native Reborn/Reset and cross-core field battery departure.")


if __name__=="__main__":
    main()
