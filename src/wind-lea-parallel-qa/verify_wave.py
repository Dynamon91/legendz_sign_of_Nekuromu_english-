"""Verify the combined Wind Lea replay and the text-record layout guards."""
import argparse
from pathlib import Path
from struct import unpack_from
from localize_early_quest_diary import ROWS,DUP

def read(path):
    return Path(path).read_bytes()

def ram(path):
    return read(path)[0x21000:0x61000]

def word(b,o):
    return unpack_from("<H",b,o)[0]

def lingual():
    original,after=map(read,("entrance.gba","combined.gba"))
    theme=[]
    for i in range(1,8):
        offset=0xfc81d4+16*i
        desc,gfx,pal,width=(a-0x8000000 for a in unpack_from("<4I",after,offset))
        assert after[offset+8:offset+12]==original[offset+8:offset+12]
        assert width>desc and gfx>width
        theme.append((width,gfx-width))
    records,refs=set(),set()
    for o,r,n,_ in ROWS:
        for old,refers in [(o,r),*((d,(p,)) for d,p in DUP.get(o,()))]:
            records.add(old)
            for ref in refers:
                refs.add(ref)
                assert unpack_from("<I",original,ref)[0]==0x8000000+old
                new=unpack_from("<I",after,ref)[0]-0x8000000
                a,b=(unpack_from("<"+"H"*n,rom,p) for rom,p in ((original,old),(after,new)))
                assert a[-1]==b[-1]==0xffff
                assert [(i,x) for i,x in enumerate(a) if x>=0xfffd]==[
                        (i,x) for i,x in enumerate(b) if x>=0xfffd]
                for width,num in theme:
                    line=[]
                    for x in b:
                        if x>=0xfffd:
                            assert sum(line)<=115
                            line=[]
                        else:
                            assert x==0 or 1574<=x<num
                            line.append(after[width+x] if x else 0)
                            if len(line)==7:
                                assert sum(line)<=115
                                line=[]
    assert len(records)==30 and len(refs)==38
    print("30 diary records, 38 redirects; no overwide translated line in seven themes.")

def gameplay(controls):
    for name,k,xp,o in (("griffin",3,55,0x1d200),("werewolf",1,55,0x1d200),
                         ("skeleton",6,55,0x1d100),("starter",0,71,0x1e300)):
        before,after=(read(f"{name}-{v}/end.sav") for v in ("stock","combined"))
        assert before[:o+16]==after[:o+16] and before[o+148:]==after[o+148:]
        # Random next-trip setup and its checksums, not the current reward.
        x,y=(a[o+16:o+144] for a in (before,after))
        for i,(l,r) in enumerate(zip(x,y)):
            if l!=r:
                assert (i in (*range(8,16),126,127) or i==0x38 and (l^r)&15==0)
        a,b=(ram(f"{name}-{v}/end.state") for v in ("stock","combined"))
        assert word(a,0x389d0)==word(b,0x389d0)==xp
        assert word(a,0x38a20)==word(b,0x38a20)==k
        print(f"{name}: correct campaign/sprite and {xp} total XP.")
    for name,actor,xp,coins in (("harpy",0x56,50,150),("mermaid",0x18,55,200)):
        reopened,first=(ram(f"{name}-combined{suffix}/end.state") for suffix in ("-reopen",""))
        assert reopened[0x389f0]==first[0x389f0]==actor
        assert word(reopened,0x389d0)==word(first,0x389d0)==xp
        assert word(reopened,0x363d4)==word(first,0x363d4)==coins
        assert reopened[0x3fbc0:0x3fc40]==first[0x3fbc0:0x3fc40]
        assert read(f"{name}-combined-reopen/end.sav")==read(f"{name}-combined/end.sav")
        seed=read(controls/f"new-{name}-mixed.sav")
        assert seed==read(f"{name}-combined-mixed/end.sav")
        print(f"{name}: {xp} XP, {coins} coins and exact Doll kept after cold restart.")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("class_two_controls",type=Path)
    opts=p.parse_args()
    lingual()
    gameplay(opts.class_two_controls)
