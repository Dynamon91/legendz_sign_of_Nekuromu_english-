"""Audit the new report text, stock portraits, and cold rewards."""
import argparse
from pathlib import Path
from struct import unpack_from
from localize_other_doll_reports import ROWS,DUP
from upgrade_old_doll import intact

def read(path):
    return Path(path).read_bytes()

def ram(path):
    return read(path)[0x21000:0x61000]

def word(b,o):
    return unpack_from("<H",b,o)[0]

def audits(source,rom):
    a,b=read(source),read(rom)
    themes=[]
    for i in range(1,8):
        off=0xfc81d4+16*i
        desc,gfx,pal,width=(n-0x8000000 for n in unpack_from("<4I",b,off))
        assert a[off+8:off+12]==b[off+8:off+12]
        assert width>desc and gfx-width>1794
        themes.append((width,gfx-width))
    records=set(); pointers=set()
    for old,refs,n,_ in ROWS:
        for location,refs2 in [(old,refs),*((l,(r,)) for l,r in DUP.get(old,()))]:
            records.add(location)
            for ref in refs2:
                pointers.add(ref)
                assert unpack_from("<I",a,ref)[0]==0x8000000+location
                new=unpack_from("<I",b,ref)[0]-0x8000000
                x,y=(unpack_from("<"+"H"*n,r,p) for r,p in ((a,location),(b,new)))
                assert x[-1]==y[-1]==0xffff
                assert [(i,x) for i,x in enumerate(x) if x>=0xfffd]==[
                        (i,x) for i,x in enumerate(y) if x>=0xfffd]
                for width,last in themes:
                    line=[]
                    for x in y:
                        if x>=0xfffd:
                            assert sum(line)<=115
                            line=[]
                        else:
                            assert x==0 or 1794<=x<last
                            line.append(b[width+x] if x else 0)
                            if len(line)==7:
                                assert sum(line)<=115
                                line=[]
    assert len(records)==44 and len(pointers)==52
    print("44 diary records and 52 redirects passed all seven theme/line checks.")

def play(wave,gargoyle):
    attempts=(("harpy",0x56,0x24a,50,150,wave/"harpy-combined"/"end.sav"),
              ("mermaid",0x18,0x20c,55,200,wave/"mermaid-combined"/"end.sav"),
              ("gargoyle",0x1f,0x213,55,300,gargoyle/"return"/"end.sav"))
    for name,actor,portrait,xp,coins,prior in attempts:
        before=read(prior)
        data=read(f"{name}-final/end.sav")
        assert before[:0x10000]==data[:0x10000]
        o=0x1d200
        assert data[:o+16]==before[:o+16] and data[o+148:]==before[o+148:]
        assert intact(data[o:o+256],b"DQT1",144)
        for i,(l,r) in enumerate(zip(before[o+16:o+144],data[o+16:o+144])):
            if l!=r:
                assert i in (*range(8,16),126,127) or i==0x38 and (l^r)&15==0
        assert word(read(f"{name}-final/2385.state"),0x19000+0x4964)==portrait
        for stage in (f"{name}-final/end.state",f"{name}-final-reopen/3155.state"):
            r=ram(stage)
            assert word(r,0x389d0)==xp and word(r,0x363d4)==coins and r[0x389f0]==actor
            assert r[0x3fbc0:0x3fc40]==data[o+16:o+144]
        assert read(f"{name}-final-reopen/end.sav")==data
    for name,portrait in (("griffin",0x202),("werewolf",0x1fe),("skeleton",0x212),("starter",0x280)):
        assert word(read(f"{name}-match/2385.state"),0x19000+0x4964)==portrait
    print("All 7 tested profile portraits are native; all 3 new report routes retained earned rewards.")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("base",type=Path)
    p.add_argument("candidate",type=Path)
    p.add_argument("wave_replays",type=Path)
    p.add_argument("gargoyle_replays",type=Path)
    a=p.parse_args()
    audits(a.base,a.candidate)
    play(a.wave_replays,a.gargoyle_replays)
