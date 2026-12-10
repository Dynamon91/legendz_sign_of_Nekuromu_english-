"""Check actual copy deltas, native ownership, and a cold reward restart."""
from pathlib import Path
from migrate_reborn import fnv,word
from struct import unpack_from

ROWS=(("hexadragon",0x1e200,0),("hexadragon-sky",0x1e200,0),
      ("skeleton",0x1d000,6),("griffin",0x1d100,3),("werewolf",0x1d100,1))

def get(path):
    return Path(path).read_bytes()

def ram(path):
    return get(path)[0x21000:0x61000]

def link(data):
    return data[0x3fbc0:0x3fc40]

def main():
    for n,o,k in ROWS:
        old=get(f"cases/{n}.sav")
        a=get(f"offline/migrated/{n}.sav")
        assert a==get(f"audit/migrated/{n}.sav")
        assert old[:o+20]==a[:o+20]
        assert old[o+22:o+164]==a[o+22:o+164]
        assert old[o+168:]==a[o+168:]
        assert word(old,o+20)==1 and word(a,o+20)==0x8000|k
        assert unpack_from("<I",a,o+164)[0]==fnv(a[o+4:o+164])
        payload=a[o+36:o+164]
        if k:
            original=ram(f"cases-{n}-mgba/3155.state")
            upgraded=ram(f"migrated-{n}-mgba/3155.state")
            assert word(upgraded,0x38a20)==k
            assert link(original)==b"\xff"*128 and link(upgraded)==payload
            assert link(get(f"migrated-{n}-sky/linked.ram"))==payload
            for path in (f"migrated-{n}-mgba",f"migrated-{n}-sky"):
                assert a==get(f"{path}/end.sav")
            assert old==get(f"cases-{n}-mgba/end.sav")
            print(f"{n}: both desktop cores restored the exact Doll without a write.")
        else:
            old_link=ram(f"{n}-old-full/2380.state")
            new_link=ram(f"{n}-upgraded-full/2380.state")
            assert link(old_link)==b"\xff"*128 and link(new_link)==payload
            assert word(new_link,0x38a20)==0
            assert ram(f"{n}-upgraded-full/end.state")[0x386ed]==1
            assert ram(f"{n}-old-full/end.state")[0x386ed]==0
            print(f"{n}: mGBA restored the exact Doll and departed on its first quest.")
    before=ram("griffin-depart/end.state")
    after=ram("griffin-return/end.state")
    reboot=ram("griffin-reopen/3155.state")
    assert word(before,0x389d0)==0
    assert word(after,0x389d0)==word(reboot,0x389d0)==55
    assert word(after,0x38a20)==word(reboot,0x38a20)==3
    assert link(after)==link(reboot)
    assert get("griffin-return/end.sav")==get("griffin-reopen/end.sav")
    print("Griffin: 55 XP and exact updated record kept after a full restart.")

if __name__=="__main__":
    main()
