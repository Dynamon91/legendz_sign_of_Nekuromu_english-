"""Reproduce the exact conversion and emulator checks using private fixtures."""
import argparse
from hashlib import sha256
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
from upgrade_old_doll import Refuse, ERASED, JOURNAL, fnv, plan, reborn, settled

ROWS=(("renamed",0x1e300,0x8000,0),("harpy",0x1d100,0x8256,0),
      ("mermaid",0x1d100,0x8218,0),("settled-mgba",0x1e100,None,2918),
      ("settled-sky",0x1e100,None,2921))

def get(path):
    return Path(path).read_bytes()

def ram(path):
    return get(path)[0x21000:0x61000]

def link(data):
    return data[0x3fbc0:0x3fc40]

def expect_refusal(data):
    try:
        plan(data)
    except Refuse:
        return
    raise AssertionError("Unsafe fixture was accepted.")

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("delayed_control",type=Path)
    p=parser.parse_args()
    for name,o,tag,xp in ROWS:
        old=get(f"inputs/{name}.sav")
        migrated=get(f"upgraded/{name}.sav")
        assert plan(old)[1:]==(o,migrated)
        assert migrated[:0x10000]==old[:0x10000]
        if tag is None:
            assert old[o:o+256]==ERASED
            assert migrated[:o]==old[:o] and migrated[o+256:]==old[o+256:]
            assert migrated[o:o+4]==b"DQT1"
            payload=migrated[o+16:o+144]
        else:
            assert migrated[:o+20]==old[:o+20]
            assert migrated[o+22:o+164]==old[o+22:o+164]
            assert migrated[o+168:]==old[o+168:]
            assert int.from_bytes(migrated[o+20:o+22],"little")==tag
            payload=migrated[o+36:o+164]
        expect_refusal(migrated)
        if name=="renamed":
            oldmem=ram("renamed-inputs-full/2380.state")
            newmem=ram("renamed-upgraded-full/2380.state")
            assert link(newmem)==payload and link(oldmem)==b"\xff"*128
            assert ram("renamed-upgraded-full/end.state")[0x386ed]==1
            assert ram("renamed-inputs-full/end.state")[0x386ed]==0
            print(f"{name}: mGBA restored exact Doll and departed.")
        else:
            for stage in ("inputs","upgraded"):
                e=payload if stage=="upgraded" else b"\xff"*128
                assert link(ram(f"{name}-{stage}-mgba/2380.state"))==e
                assert link(get(f"{name}-{stage}-sky/linked.ram"))==e
                expected=old if stage=="inputs" else migrated
                assert get(f"{name}-{stage}-mgba/end.sav")==expected
                assert get(f"{name}-{stage}-sky/end.sav")==expected
            for mem in (ram(f"{name}-upgraded-mgba/3155.state"),get(f"{name}-upgraded-sky/linked.ram")):
                assert int.from_bytes(mem[0x389d0:0x389d2],"little")==xp
            print(f"{name}: exact Doll in both desktop cores; XP {xp}.")
    # Real late retry (same departure ID, different native return time)
    # must refuse; do not identify old settled records based on key prefix.
    expect_refusal(p.delayed_control.read_bytes())
    # Same nickname/serial/owner and class, but opposite native payload.
    g=bytearray(get("inputs/harpy.sav"))
    h=get("inputs/mermaid.sav")
    o=0x1d100
    assert g[o+4:o+36]==h[o+4:o+36]
    wrong=g.copy()
    wrong[o:o+256]=h[o:o+256]
    expect_refusal(wrong)
    dup=g.copy()
    dup[0x1ef00:0x1f000]=h[o:o+256]
    expect_refusal(dup)
    damaged=g.copy()
    damaged[o+36]^=1
    struct.pack_into("<I",damaged,o+164,fnv(damaged[o+4:o+164]))
    expect_refusal(damaged)
    expect_refusal(g[:0x10000])
    # Permitted changes in an unrelated upper region do not invalidate this
    # binding, and they survive the copy. A matching damaged slot will refuse.
    unrelated=bytearray(get("inputs/settled-sky.sav"))
    unrelated[0x1efff]^=1
    _,slot,new=plan(unrelated)
    assert slot==0x1e100 and new[0x1efff]==unrelated[0x1efff]
    full=bytearray(get("inputs/settled-sky.sav"))
    for offset in JOURNAL:
        if full[offset:offset+256]==ERASED:
            full[offset]=0
    expect_refusal(full)
    # CLI same-file and existing-target checks cannot overwrite.
    orig=get("inputs/harpy.sav")
    with tempfile.TemporaryDirectory() as td:
        target=Path(td)/"test.sav"
        target.write_bytes(b"keep")
        for path in (target,Path("inputs/harpy.sav")):
            r=subprocess.run([sys.executable,"upgrade_old_doll.py","inputs/harpy.sav",str(path)],
                             stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=False)
            assert r.returncode==2
        assert target.read_bytes()==b"keep"
    assert get("inputs/harpy.sav")==orig
    print("Wrong, conflicting, altered, full and partial saves all refused.")

if __name__=="__main__":
    main()
