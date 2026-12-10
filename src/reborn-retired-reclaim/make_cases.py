#!/usr/bin/env python3
"""Construct disposable cases from authentic older guard-lab batteries."""
import argparse
from pathlib import Path

p=argparse.ArgumentParser(description=__doc__)
p.add_argument("full",type=Path)
p.add_argument("sky_hatch",type=Path)
p.add_argument("quest_return",type=Path)
p.add_argument("output",type=Path)
a=p.parse_args()
full, sky, quest = [b.read_bytes() for b in (a.full,a.sky_hatch,a.quest_return)]
D,E,T=0x1d000,0x1e000,0x1f000
FF=b"\xff"*256
assert len(full)==len(sky)==len(quest)==0x20000
assert all(full[o:o+4]==b"\x00QS1" for o in range(D,T,256))


def record(src, tag):
    matches=[o for o in range(D,T,256) if src[o:o+4]==tag]
    o,=matches
    return src[o:o+256]


dqr=record(sky,b"DQR1")
dqt=record(quest,b"DQT1")
a.output.mkdir()


def save(name, changes):
    out=bytearray(full)
    for o,b in changes:
        out[o:o+len(b)]=b
    with (a.output/f"{name}.sav").open("xb") as f:
        f.write(out)


save("retired",[])
save("append-before-erase",[(E,FF)])
save("protect-live-starter",[(D,dqr)])
save("protect-live-return",[(E,dqt),(D+256,b"\x00"+dqr[1:]),(D+512,b"\x00"+dqt[1:])])
save("protect-bad-checksum",[(D+140,bytes([full[D+140]^1]))])
save("both-protected",[(D,dqr),(E,b"FUTR")])
save("torn-tag-protected",[(D,b"\xffQR\xff")])
