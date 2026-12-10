#!/usr/bin/env python3
"""Verify the alternate first-slot Doll using separate battery-only restarts."""
from pathlib import Path
import struct

EWRAM=0x21000
LINK=0x3fbc0


def get(path):
    return Path(path).read_bytes()


def ram(path):
    return get(path)[EWRAM:EWRAM+0x40000]


def main():
    before=get("skeleton/end.sav")
    assert len(before)==0x20000 and before[0x1d000:0x1d004]==b"DQR1"
    assert get("skeleton-english/end.sav")==before
    assert get("skeleton-cold/end.sav")==before
    exact=before[0x1d024:0x1d0a4]
    assert exact==ram("skeleton/3300.state")[LINK:LINK+128]
    assert exact==ram("skeleton-cold/3155.state")[LINK:LINK+128]
    mix=get("skeleton-with-hexa.sav")
    assert mix[0x1e000:0x1e004]==b"DQR1"
    assert mix[0x1e024:0x1e0a4]!=exact
    assert get("mixed-cold/end.sav")==mix
    assert ram("mixed-cold/3155.state")[LINK:LINK+128]==exact

    depart=get("skeleton-depart/end.sav")
    assert depart[0x1b000:0x1b004]==b"DQM\x02"
    result=get("skeleton-return/end.sav")
    assert result==get("skeleton-reopen/end.sav")
    english=get("skeleton-english-return/end.sav")
    assert len(english)==len(result)
    assert english==get("skeleton-english-reopen/end.sav")
    # Same native campaign/quest result. Only the encoded returned Doll
    # and its FNV field varied between these independent replays.
    assert {i for i,(l,r) in enumerate(zip(result,english)) if l!=r} <= set(range(0x1d110,0x1d194))
    after_english=ram("skeleton-english-reopen/3155.state")
    assert struct.unpack_from("<H",after_english,0x389d0)[0]==55
    assert after_english[LINK:LINK+128]==english[0x1d110:0x1d190]
    sky=get("sky-skeleton/linked.ram")
    assert get("sky-skeleton/end.sav")==mix
    assert sky[LINK:LINK+128]==exact
    assert result[0x1d100:0x1d104]==b"DQT1"
    new=result[0x1d110:0x1d190]
    assert new!=exact
    for checkpoint,xp,record in (
        ("skeleton-depart/end.state",0,depart[0x1b00c:0x1b08c]),
        ("skeleton-return/end.state",55,new),
        ("skeleton-reopen/3155.state",55,new),
    ):
        a=ram(checkpoint)
        assert struct.unpack_from("<H",a,0x389d4)[0]==0x3c
        assert struct.unpack_from("<H",a,0x389d0)[0]==xp
        assert a[LINK:LINK+128]==record
    print("Skeleton's own record, Wind Lea reward, and unchanged cold reopens verified.")


if __name__=="__main__":
    main()
