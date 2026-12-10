#!/usr/bin/env python3
"""Wind Lea: 30 traced Griffin/Werewolf diary records, preserving record/control sizes."""
from pathlib import Path
from hashlib import sha256
from struct import unpack_from
import argparse

ROWS=(
 (0x9f4e1c,(0xfd25a0,0xfd26c0,0xfd26c4,0xfd26c8,0xfd26d0),15,("All right...","Let's go.")),
 (0x9f0378,(0xfd1fb8,0xfd20d8,0xfd20dc,0xfd20e0,0xfd20e8),15,("So.","Time to","move out.")),
 (0x9f4e72,(0xfd25a8,),30,("...","Matchup...","OK.","My level...","Good enough.")),
 (0x9f509a,(0xfd25cc,),31,("...","This","place...","Nobody's","cleared it.")),
 (0x9f52d6,(0xfd25fc,),26,("...","A","meadow...","Wind type.","...")),
 (0x9f55f8,(0xfd263c,),17,("...","A foe","appeared...")),
 (0x9f5744,(0xfd265c,),17,("...","Wind","picked up...")),
 (0x9f5948,(0xfd2694,),23,("...","I feel","a little","better now.")),
 (0x9f5b8c,(0xfd26e4,),13,("Power...","+5.")),
 (0x9f5e50,(0xfd2778,),25,("I know...","you're","there...","Come out.")),
 (0x9f62d0,(0xfd27f4,),18,("...","...","Here goes.")),
 (0x9f03cc,(0xfd1fc0,),25,("Hmph... Level","aside,","I've got the","edge.")),
 (0x9f061c,(0xfd1fe4,),39,("Let's see...","Nobody's","cleared","this place.","Guess I'll","do it.")),
 (0x9f099a,(0xfd2014,),37,("It's","so calm","out here...","Even I","could use","a nap.")),
 (0x9f0dea,(0xfd2054,),36,("A frontal","attack?","Predictable.","Did you think","you'd beat me?")),
 (0x9f1054,(0xfd2084,),12,("Huh?","What's this?")),
 (0x9f10c4,(0xfd2090,),19,("Tch.","This thing?","Not interested.")),
 (0x9f1980,(0xfd21b8,),24,("Well...","Where are","you","hiding?")),
 (0x9f1f2a,(0xfd2220,),25,("Quick.","Let's wrap","this up.","I need a nap.")),
)
# Stock copies of the same original records on neighboring diary branches.
DUP={
    0x9f5948:((0x9f5a30,0xfd26ac),(0x9f5aaa,0xfd26b8)),
    0x9f5e50:((0x9f5fc2,0xfd27a0),(0x9f6184,0xfd27d4)),
    0x9f62d0:((0x9f638c,0xfd2808),(0x9f6516,0xfd2830),(0x9f6562,0xfd2838)),
    0x9f1054:((0x9f106c,0xfd2088),),
    0x9f10c4:((0x9f12dc,0xfd20c0),(0x9f135e,0xfd20cc),(0x9f13dc,0xfd20e4)),
}
BASE=("74048f07f41e3970dbf2636da3e3712f85b7a88ae69afbd60de1f6c90e6fa5e9",
      "d67f7221c380c5cf247678b7d506054d17c0f924bd67b145f0ca2ed8460677d8")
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
        assert g-w==1574 and w-d==1574*20
        top=max(max(unpack_from("<4H",source,d+j*20+12)) for j in range(1574))
        starts[d]=g+2+max((top+1)*32,unpack_from("<H",source,g)[0])
    def store(data,at,payload):
        end=at+len(payload)
        if at in starts:
            end_old=starts[at]
            assert end>=end_old and data[at:end_old]==source[at:end_old]
            assert source[end_old:end]==b"\xff"*(end-end_old),(hex(at),hex(end_old),hex(end))
        else:
            assert source[at:end]==b"\xff"*len(payload),hex(at)
        data[at:end]=payload
    copies=[]
    for old,refs,n,lines in ROWS:
        for location,reference in DUP.get(old,()):
            assert source[old:old+2*n]==source[location:location+2*n]
            copies.append((location,(reference,),n,lines))
    env.update(BASE=old_hash,FIRST=1574,DIARY_POOL=0x12f4200,RECORDS=ROWS+tuple(copies),
               FONT_BANKS=tuple(starts),store=store)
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
