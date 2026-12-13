#!/usr/bin/env python3
"""Compare matched native 240x160 frames and untouched input batteries."""
import argparse
from hashlib import sha256
from pathlib import Path
from PIL import Image,ImageChops

SEED="8360fb829748fc7adb131d12d834d4e8a80a254f64aa94fa8adbb96916fd87b7"
BOXES={
    "reborn-list-again": (32,10,95,22),
    "reborn-exit-prompt": (72,122,207,150),
    "reborn-return2": (32,10,175,134),
    "re-result2": None,
    "re-recovered": None,
}

def check(base, candidate):
    for name in (base,candidate):
        battery=(name/"in.sav").read_bytes()
        assert len(battery)==131072 and sha256(battery).hexdigest()==SEED
        assert "xp=288 active=0" in (name/"log").read_text().splitlines()[-2]
    for name,expected in BOXES.items():
        a=Image.open(base/f"{name}.ppm").convert("RGB")
        b=Image.open(candidate/f"{name}.ppm").convert("RGB")
        assert a.size==b.size==(240,160)
        got=ImageChops.difference(a,b).getbbox()
        assert got==expected,(name,got,expected)
        print(name,got)
    print("Both input batteries unchanged; matched recovery and subsequent field frames identical.")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("baseline",type=Path)
    p.add_argument("candidate",type=Path)
    a=p.parse_args()
    check(a.baseline,a.candidate)
