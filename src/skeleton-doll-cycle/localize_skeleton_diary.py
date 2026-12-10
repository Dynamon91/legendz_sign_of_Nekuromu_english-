#!/usr/bin/env python3
"""Localize four traced Skeleton diary records using the existing font pipeline."""
import argparse
from hashlib import sha256
from pathlib import Path

BASE="1cf9d3487b26d8ec22cb6a44011bb0293bbb42349b6b73002127bb367aa1dccf"
FROM="8de02a38eb9acb7c564bc236aff79e94224444327cb4f8ba4b404c358f623777"
ROWS=(
    (0x9fd9ac,(0xfd307c,),33,(
        "That boss","is taking","forever...","Maybe it's","naptime?")),
    (0x9fe11c,(0xfd30e4,),42,(
        "...and","there it is!","Just as I","said that.","No prob.","I'll win","anyway!")),
    (0x9fe674,(0xfd3124,),72,(
        "Woo-hoo!","Did you see","that?","I looked cool,","right?",
        "Woo-hoo!","I","pulled it off!","That's my","real","power, you","know?")),
    (0x9fec2e,(0xfd3168,),47,(
        "This","adventure","was a hit!","Nice!","Next","time,","count on me.","I've got this!")),
)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("previous_builder",type=Path)
    p.add_argument("source",type=Path)
    p.add_argument("output",type=Path)
    p.add_argument("--font",required=True,type=Path)
    a=p.parse_args()
    tool=a.previous_builder.read_bytes()
    if sha256(tool).hexdigest()!=FROM:
        raise ValueError("Expected the pinned Wind Lea font pipeline.")
    env={"__name__":"wind_lea_first_diary"}
    exec(compile(tool,str(a.previous_builder),"exec"),env)
    env.update(BASE=BASE,FIRST=0x566,DIARY_POOL=0x12f0000,RECORDS=ROWS,
               FONT_BANKS=tuple(0x1204000+0x20000*i for i in range(7)))
    data=env["build"](a.source.read_bytes(),a.font)
    with a.output.open("xb") as f:
        f.write(data)
    print(sha256(data).hexdigest())
