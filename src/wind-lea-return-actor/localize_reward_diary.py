#!/usr/bin/env python3
"""Translate the traced Griffin and Werewolf Wind Lea endings."""
import argparse
from hashlib import sha256
from pathlib import Path

BASE="9a7a7542fd8e9ade2b5f8c282cb9693d7409b00ad5e87e564c1799be91bdee93"
FROM="8de02a38eb9acb7c564bc236aff79e94224444327cb4f8ba4b404c358f623777"
ROWS=(
    (0x9f661a,(0xfd2848,),22,("...", "I won...", "Naturally.", "...")),
    (0x9f6938,(0xfd288c,),26,("...", "Quest", "complete.", "Time to go.")),
    (0x9f2324,(0xfd2260,),28,("Hmph.", "Of course I'd", "win...", "It was", "easy.")),
    (0x9f26da,(0xfd22a4,),48,("Made it", "back", "in one piece", "again...", "When I get", "in,", "I'll brew", "hot coffee.")),
)

def main():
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
    env.update(BASE=BASE,FIRST=1504,DIARY_POOL=0x12f4000,RECORDS=ROWS,
               FONT_BANKS=(0x10d0000,0x11d0000,0x1da0000,0x1480000,
                           0x14a0000,0x1590000,0x1b71000))
    data=env["build"](a.source.read_bytes(),a.font)
    with a.output.open("xb") as f:
        f.write(data)
    print(sha256(data).hexdigest())

if __name__=="__main__":
    main()
