#!/usr/bin/env python3
"""Wind Lea: five traced Gold Pit diary records, preserving record/control sizes."""
from pathlib import Path
from hashlib import sha256
from struct import unpack_from
import argparse

ROWS=(
 (0x9ee398,(0xfd1d40,),42,("Hmm.","There's","nothing here.","How boring!","How far","do I have to","keep going?")),
 (0x9ee58e,(0xfd1d5c,),58,("My quest","went","just fine","until a","foe","lunged at me!","What a","nasty jerk.","I sent it","packing.")),
 (0x9ee990,(0xfd1d8c,),20,("I pressed on","and spotted","scary stuff!")),
 (0x9eee2a,(0xfd1dd8,),37,("I","don't like","this.","It creeps","me out.","I kept","right on going.")),
 (0x9ef5e4,(0xfd1ee4,),40,("Phew!","My throat","is dry.","My belly","is empty.","Can we","wrap this up?")),
)
DUP={}
BASE=("ebd020abce30d6264b54dde0dac2e97768a218a986121e829420ca60ed56efd3",)
TOOL="8de02a38eb9acb7c564bc236aff79e94224444327cb4f8ba4b404c358f623777"

def build(source, tool, font):
    old_hash=sha256(source).hexdigest()
    if old_hash not in BASE or sha256(tool).hexdigest()!=TOOL:
        raise ValueError("This overlay expects a pinned Wind Lea lab ROM and diary builder.")
    env={"__name__":"wind_lea_first_diary"}
    exec(compile(tool,"wind_lea_first_diary.py","exec"),env)
    starts={}
    for theme in range(1,8):
        d,g,p,w=[x-0x8000000 for x in unpack_from("<4I", source,0xfc81d4+16*theme)]
        assert g-w==2244 and w-d==2244*20
        top=max(max(unpack_from("<4H",source,d+j*20+12)) for j in range(2244))
        starts[d]=g+2+max((top+1)*32,unpack_from("<H",source,g)[0])
    def store(data,at,payload):
        end=at+len(payload)
        if at in starts:
            end_old=starts[at]
            assert end>=end_old and data[at:end_old]==source[at:end_old]
            assert source[end_old:end]==b"\xff"*(end-end_old),(hex(at),hex(end_old),hex(end))
        else:
            assert source[at:end]==data[at:end]==b"\xff"*len(payload),hex(at)
        data[at:end]=payload
    copies=[]
    for old,refs,n,lines in ROWS:
        for location,reference in DUP.get(old,()):
            assert source[old:old+2*n]==source[location:location+2*n]
            copies.append((location,(reference,),n,lines))
    env.update(BASE=old_hash,FIRST=2244,DIARY_POOL=0x12f5200,RECORDS=ROWS+tuple(copies),
               STRIDE=0x28000,FONT_BANKS=tuple(starts),store=store)
    return env["build"](source,font)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("previous_builder",type=Path)
    p.add_argument("source",type=Path)
    p.add_argument("output",type=Path)
    p.add_argument("--font",required=True,type=Path)
    a=p.parse_args()
    data=build(a.source.read_bytes(),a.previous_builder.read_bytes(),a.font)
    with a.output.open("xb") as f: f.write(data)
    print(sha256(data).hexdigest())
