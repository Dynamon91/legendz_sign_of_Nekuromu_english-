#!/usr/bin/env python3
"""Wind Lea: 44 traced Harpy/Mermaid/Gargoyle diary records, preserving record/control sizes."""
from pathlib import Path
from hashlib import sha256
from struct import unpack_from
import argparse

ROWS=(
 (0x9f2774,(0xfd22ac,0xfd23cc,0xfd23d0,0xfd23d4,0xfd23dc),25,("Well then,","off on","our quest","we go!")),
 (0x9f2888,(0xfd22c0,),38,("Hmm...","the matchup","and my","level seem","so plain.","That's not me.")),
 (0x9f2a10,(0xfd22d8,),37,("Actually,","I'll be","the first","to clear","this place.","Just watch!")),
 (0x9f2dae,(0xfd2308,),39,("It feels","so gentle","here.","I can recharge","my healing","power, I bet.")),
 (0x9f32ea,(0xfd2348,),40,("Oh...","An enemy","who fights","head-on?","How polite.","Beat it, though!")),
 (0x9f35a2,(0xfd237c,),18,("Oh...","A pillar?","It's broken!")),
 (0x9f360e,(0xfd2384,),20,("A bad feeling...","Let's keep","moving!")),
 (0x9f3eb4,(0xfd24ac,),32,("Well...","it's about","time, huh?","Come out","from anywhere!")),
 (0x9f44c2,(0xfd2514,),26,("You too?","Looks like you","could use","healing power!")),
 (0x9f4c52,(0xfd2584,),31,("Aw...","I lost!","I'll pay","you back","tenfold.")),
 (0x9f4dba,(0xfd259c,),49,("I know!","In my report,","I'll just say","I cleared it!","No one","will ever","know. Hee!")),
 (0x9f294c,(0xfd22cc,),31,("Hang on!","Why this place?","Can't I","just back","out?")),
 (0x9f34f0,(0xfd2364,),20,("Oh...","What is","this doing","here?")),
 (0x9f36d0,(0xfd2394,),21,("I'm worn out.","I could","use a break.")),
 (0x9f3a44,(0xfd23f4,),13,("Defense","went up 1!")),
 (0x9f4aee,(0xfd256c,),38,("Phew!","That was","a close one...","It doesn't","even feel like","I did it.")),
 (0x9f4d68,(0xfd2598,),41,("Oh...","Ugh","I've worked","up a sweat.","I want to get","home and","take a shower!")),
)
DUP={0x9f360e:((0x9f36a8,0xfd2390),(0x9f373a,0xfd239c),(0x9f37e2,0xfd23a8),
                (0x9f3874,0xfd23b4),(0x9f3910,0xfd23c0),(0x9f39a4,0xfd23d8))}
GARGOYLE=(
 (0x9f699e,(0xfd2894,0xfd29b4,0xfd29b8,0xfd29bc,0xfd29c4),14,("All right!","Let's move!")),
 (0x9f6a04,(0xfd289c,),35,("Element?","Level?","What's that?","I've","got an edge?","For real?")),
 (0x9f6c24,(0xfd28c0,),35,("Here?","No one's","done","this quest?","Then I'll","be first!")),
 (0x9f6f6e,(0xfd28f0,),45,("Wide open.","Feels great!","I could","go for a nap.","Hm...","I'm alone.","Nap time!")),
 (0x9f73e2,(0xfd2930,),42,("I was out","for a walk.","A foe came,","so I beat it","up to pass","the time!")),
 (0x9f760a,(0xfd2948,),15,("Roaar!","What's this?!")),
 (0x9f7760,(0xfd2970,),20,("No idea,","but I'm taking","a break!")),
 (0x9f7c7e,(0xfd2a0c,),14,("M. Defense","+3!")),
 (0x9f7f76,(0xfd2a94,),24,("I'm late.","Shouldn't","nap","that long!")),
 (0x9f854a,(0xfd2afc,),26,("You the boss?","Sorry","for the wait!","Let's go!")),
 (0x9f88ea,(0xfd2b3c,),30,("Roaar!","I beat it!","I'm so","strong!")),
 (0x9f8d1e,(0xfd2b80,),35,("Roaar!","Quest done!","Dinner!","I can eat","all I want!")),
)
ROWS += GARGOYLE
DUP.update({
 0x9f760a:((0x9f7628,0xfd294c),(0x9f7646,0xfd2950),(0x9f7664,0xfd2954),
           (0x9f7682,0xfd2958),(0x9f76a0,0xfd295c),(0x9f76be,0xfd2960),(0x9f76dc,0xfd2964)),
 0x9f7760:((0x9f7884,0xfd2988),(0x9f7a3e,0xfd29ac)),
})
BASE=("a9c31ef59894478cba4de1343c3fdbe9e569f06a0599a9b97782dccda67e4f2d",)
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
        assert g-w==1794 and w-d==1794*20
        top=max(max(unpack_from("<4H",source,d+j*20+12)) for j in range(1794))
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
    env.update(BASE=old_hash,FIRST=1794,DIARY_POOL=0x12f4800,RECORDS=ROWS+tuple(copies),
               STRIDE=0x28000,FONT_BANKS=tuple(0x14d0000 if i==3 else at for i,at in enumerate(starts)),store=store)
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
