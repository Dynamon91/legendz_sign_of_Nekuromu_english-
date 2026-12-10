#!/usr/bin/env python3
"""Use already-verified stock map portraits in the Auto-Quest arrival panel."""
import argparse
from hashlib import sha256
from pathlib import Path
from keystone import Ks, KS_ARCH_ARM, KS_MODE_THUMB

ADDR=0x09435200
INPUTS={
    "a9c31ef59894478cba4de1343c3fdbe9e569f06a0599a9b97782dccda67e4f2d",
    "11a1029890f1e80dad87d1a3002295bb017de3c85eeb8ee7a21172f6e83b1db6",
    "02a7a61d9a688f88a2d266f48f9189e526a869ff8fab71264dddd14b8abfdd3e",
}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    data=bytearray(a.source.read_bytes())
    if sha256(data).hexdigest() not in INPUTS:
        raise ValueError("Expected the pinned parallel Wind Lea build or verified diary overlay.")
    ks=Ks(KS_ARCH_ARM,KS_MODE_THUMB)
    def asm(file):
        return bytes(ks.asm(Path(__file__).with_name(file).read_text(),ADDR)[0])
    before,after=asm("prior_diary_portrait.s"),asm("matching_diary_portrait.s")
    at=ADDR-0x08000000
    if len(after)<len(before) or data[at:at+len(before)]!=before or data[at+len(before):at+len(after)]!=b"\xff"*(len(after)-len(before)):
        raise ValueError("Portrait helper or reserved space differs.")
    data[at:at+len(after)]=after
    with a.output.open("xb") as f:
        f.write(data)
    print(sha256(data).hexdigest())

if __name__=="__main__":
    main()
