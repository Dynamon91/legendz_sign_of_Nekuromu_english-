#!/usr/bin/env python3
"""Build copy-only cases exercising the real Griffin/Werewolf key collision."""
import argparse
from pathlib import Path

p=argparse.ArgumentParser(description=__doc__)
for name in ("griffin_old", "werewolf_old", "griffin_new", "werewolf_new", "output"):
    p.add_argument(name,type=Path)
a=p.parse_args()
g0,w0,g1,w1=[x.read_bytes() for x in (a.griffin_old,a.werewolf_old,a.griffin_new,a.werewolf_new)]
S,O=0x1d100,0x1e000
assert all(len(x)==0x20000 and x[S:S+4]==b"DQR1" for x in (g0,w0,g1,w1))
assert g0[S+4:S+36]==w0[S+4:S+36] and g0[S+36:S+164]!=w0[S+36:S+164]
assert g1[S+4:S+20]==w1[S+4:S+20] and g1[S+22:S+36]==w1[S+22:S+36]
assert g1[S+20:S+22]==b"\x03\x80" and w1[S+20:S+22]==b"\x01\x80"
assert w1[O:O+256]==g1[O:O+256]==b"\xff"*256
a.output.mkdir()


def put(src, slot, record):
    return src[:slot]+record+src[slot+256:]


cases={
    "legacy-wrong":put(g0,S,w0[S:S+256]),
    "new-wrong":put(g1,S,w1[S:S+256]),
    "new-mixed-griffin":put(g1,O,w1[S:S+256]),
    "new-mixed-werewolf":put(w1,O,g1[S:S+256]),
    "new-legacy-only":put(g1,S,g0[S:S+256]),
}
for name,value in cases.items():
    with (a.output/f"{name}.sav").open("xb") as f:f.write(value)
