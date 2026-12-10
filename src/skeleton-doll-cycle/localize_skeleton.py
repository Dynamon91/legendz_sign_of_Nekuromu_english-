#!/usr/bin/env python3
"""Translate the two native Skeleton nickname pages, retaining its variable."""
import argparse
from hashlib import sha256
from pathlib import Path
import string
import struct

BASE="11709afed1f01e5798b99209837e82b2993d48269bb4ee1694ab6a53d39e7155"
START=0x6366b2
ORIGINAL=bytes.fromhex(
    "54009f006c00a200c2000000ecff0600c400fdff0200020035004e002e0000000700160002004d0010003700c400feff"
    "1500060015000600fdff020002005f007f005e0000000c001300290026001500c400feff"
)
EN={c:0xa4+i for i,c in enumerate(string.ascii_uppercase)}
EN.update({c:0x2d5+i for i,c in enumerate(string.ascii_lowercase+" !?.,'-&()+:/@")})
EN[" "]=0


def line(text,size):
    assert len(text)<=size
    return tuple(EN[c] for c in text.ljust(size))


def build(src):
    if sha256(src).hexdigest()!=BASE:
        raise ValueError("Expected the pinned Reborn journal reuse lab.")
    assert src[START:START+len(ORIGINAL)]==ORIGINAL
    words=(*line("Whoa, ",6),0xffec,*line("?!",2),0xfffd,
           *line("I like it!",13),0xfffe,
           *line("Hey!",4),0xfffd,*line("Great taste!",12),0xfffe)
    old=struct.unpack(f"<{len(ORIGINAL)//2}H",ORIGINAL)
    assert len(words)==len(old)
    assert [i for i,w in enumerate(words) if w>=0xff00]==[i for i,w in enumerate(old) if w>=0xff00]
    patched=struct.pack(f"<{len(words)}H",*words)
    return src[:START]+patched+src[START+len(patched):]


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open("xb") as f:
        f.write(patched)
    print(sha256(patched).hexdigest())
