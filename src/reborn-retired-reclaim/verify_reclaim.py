#!/usr/bin/env python3
"""Verify eligible reclamation never writes outside one intended sector."""
from pathlib import Path
import struct

D, E = 0x1d000, 0x1e000
FF = b"\xff"

# Scope of the observed native Doll save: one 4 KiB sector may be reclaimed,
# or one previously free slot filled. Earlier save bytes aren't distributed.
CASES = {
    "retired": (D, True),
    "append-before-erase": (E, False),
    "protect-live-starter": (E, True),
    "protect-live-return": (D, True),
    "protect-bad-checksum": (E, True),
    "both-protected": (None, False),
    "torn-tag-protected": (E, True),
}


def get(path):
    return Path(path).read_bytes()


def check_record(save, o):
    assert save[o:o+4] == b"DQR1"
    h = 0x811c9dc5
    for b in save[o+4:o+164]:
        h = ((h ^ b) * 0x01000193) & 0xffffffff
    assert struct.unpack_from("<I",save,o+164)[0] == h
    assert save[o+168:o+256] == FF*88


def main():
    new_campaign = get("starter-reborn-mgba.sav")[:0x10000]
    for name,(offset,erase) in CASES.items():
        before, after = get(f"matrix/{name}.sav"), get(f"{name}/end.sav")
        assert len(before)==len(after)==0x20000
        if offset is None:
            assert before==after
            print(f"{name}: blocked, every byte preserved")
            continue
        # Independent hatches can have different native base-stat rolls.
        # Only those native mirrored fields and checksums may vary.
        lower = after[:0x10000]
        allowed = {0xc, 0x10, 0x100c, 0x1010}
        for start in (0x233e, 0x46f6, 0x833e, 0xa6f6):
            allowed.update(range(start, start+0x14))
        assert {i for i,(l,r) in enumerate(zip(lower,new_campaign)) if l!=r} <= allowed
        check_record(after,offset)
        ram=get(f"{name}/27850.state")[0x21000:]
        assert after[offset+36:offset+164]==ram[0x3fbc0:0x3fc40]
        size=4096 if erase else 256
        assert before[0x10000:offset]==after[0x10000:offset]
        assert before[offset+size:]==after[offset+size:]
        if erase:
            assert after[offset+256:offset+4096]==FF*(4096-256)
        else:
            assert before[offset:offset+256]==FF*256
        print(f"{name}: wrote {offset:#x}, all other journal bytes preserved")
    first = get("fresh-first/end.sav")
    assert len(first)==0x20000
    assert first[0x1b000:0x1b004]==b"DQM\x02"
    assert first[D:D+256]==get("retired/end.sav")[D:D+256]
    finished_quest=get("reclaimed-return/end.sav")
    assert finished_quest==get("reclaimed-reopen/end.sav")
    assert finished_quest[D+256:D+260]==b"DQT1"
    for folder, frame, xp in (("fresh-first","end",21),
                              ("reclaimed-return","end",71),
                              ("reclaimed-reopen","3155",71)):
        ram=get(f"{folder}/{frame}.state")[0x21000:]
        assert struct.unpack_from("<H",ram,0x389d0)[0]==xp
        if folder != "fresh-first":
            assert ram[0x3fbc0:0x3fc40]==finished_quest[D+272:D+400]
    print("mGBA cold departure, return and reopen retained the exact Doll and 50 XP.")
    seed=get("sky-retired-seed.sav")
    before=get("sky-final/before-reclaim.sav")
    after=get("sky-final/after-reclaim.sav")
    finished=get("sky-final/28990.sav")
    assert before==seed
    assert after==seed[:E]+FF*4096+seed[E+4096:]
    assert get("sky-cut-reopen/reopened.sav")==after
    xp=struct.unpack_from("<H",get("sky-cut-reopen/continue.ram"),0x389d0)[0]
    assert xp==2921
    assert finished[D:E]==seed[D:E]
    check_record(finished,E)
    retried = get("sky-cut-retry/28990.sav")
    assert retried == finished
    assert "sector=1e000" not in Path("sky-cut-retry/log").read_text()
    print("SkyEmu: cut after reclaim reopened 2,921 XP; retry used the freed slot.")
    published=get("guarded-reborn-published.sav")
    renamed=get("sky-renamed/28990.sav")
    old, new = 0x1e200, 0x1e300
    assert renamed[0x10000:new]==published[0x10000:new]
    assert renamed[new+256:]==published[new+256:]
    assert published[old:old+4]==b"DQR1"
    check_record(renamed,new)
    assert renamed[new+20:new+36]==published[old+20:old+36]
    assert renamed[new+4:new+10]==bytes.fromhex("a400e002e002")
    assert renamed[new+10:new+12]==b"\xff"*2
    assert renamed==get("sky-renamed-cold/reopened.sav")
    ram=get("sky-renamed-cold/reopened.ram")
    assert ram[0x389d8:0x389e0]==bytes.fromhex("a400e002e002ffff")
    print("Distinct nickname retry created a new record without replacing the old one.")


if __name__=="__main__":
    main()
