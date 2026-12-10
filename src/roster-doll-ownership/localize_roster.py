#!/usr/bin/env python3
"""Translate the four native Griffin/Werewolf nickname responses."""
import argparse
from hashlib import sha256
from pathlib import Path
import struct
import string

BASE="1d78e51ba8dd56756915d39d2d3fec320fb301df77ea046b3a520cbecc13d40f"
EN={c:0xa4+i for i,c in enumerate(string.ascii_uppercase)}
EN.update({c:0x2d5+i for i,c in enumerate(string.ascii_lowercase+" !?.,'-&()+:/@")})
EN[" "]=0


def text(s):
    return [EN[c] for c in s]


def build(src):
    if sha256(src).hexdigest()!=BASE:
        raise ValueError("Expected the pinned species-bound lab.")
    out=bytearray(src)
    rows=(
        (0x6365c2,"c300c300ecffc300c300fdffc300c3001f0036001f00360039001500c300c300feff",
         ([0xc3,0xc3,0xffec,0xc3,0xc3],text("Not bad..."))),
        (0x6365e4,"c300c3000f002a003c001a00c300c300fdffc300c30026002b000c0008000000100019002100c300c300feff",
         (text("Well..."),text("Let's go."))),
        (0x6364f6,"ecff0600c300fdff1c002100c30000001f00010000000f002a003c0077005d0014000d0029000600feff",
         ([0xffec,EN["?"],0xc3],text("That'll do."))),
        (0x636520,"15002f000200120007000100020016000000150028000f00030039001500fdff35004e00000026002b000c0008001000190021003700c400feff",
         (text("We'll be a team"),text("for a while."))),
    )
    for o,oldhex,(first,second) in rows:
        old=bytes.fromhex(oldhex)
        assert src[o:o+len(old)]==old,hex(o)
        native=struct.unpack(f"<{len(old)//2}H",old)
        split=native.index(0xfffd)
        last=len(native)-split-2
        assert len(first)<=split and len(second)<=last
        new=(*first,*([0]*(split-len(first))),0xfffd,*second,*([0]*(last-len(second))),0xfffe)
        assert [(i,w) for i,w in enumerate(new) if w>=0xff00]==[(i,w) for i,w in enumerate(native) if w>=0xff00]
        out[o:o+len(old)]=struct.pack(f"<{len(new)}H",*new)
    return out


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path);p.add_argument("output",type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open("xb") as f:f.write(patched)
    print(sha256(patched).hexdigest())
