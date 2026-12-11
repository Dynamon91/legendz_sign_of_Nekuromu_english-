#!/usr/bin/env python3
"""Hide duplicate Japanese Fortress and Lava subtitles, not the English art."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

BASE="453489884c031edd652dc793d79d7767c440e87d189bb90939049eb587d18e3b"
ROM=0x08000000
ROWS=(
    (0xfc9868,(0x3380e8,0x338152,0x338194,0x3381b6),3,
     (22,23,24,25,27,28,29,30,26,31,32,33,34,35,36)),
    (0xfc9a68,(0x345d7a,0x345e28,0x345e6a,0x345e8c),4,
     (36,37,38,39,41,42,43,44,40,45,46,47,48,49,50)),
)
SUBTITLE_HEADER=(32,30,0x4000,0x8000,0,0,0x8000,32,8,0,
                 0x4010,0x4000,10,0,16,32,14,0)

def build(src):
    if sha256(src).hexdigest()!=BASE:
        raise ValueError("Expected the pinned Ancient City arrival build.")
    out=bytearray(src)
    for ref,addresses,blank,indices in ROWS:
        if unpack_from('<4I',src,ref)!=tuple(ROM+x for x in addresses):
            raise ValueError("Unexpected battle banner asset table.")
        _,subtitle,palette,tiles=addresses
        original=SUBTITLE_HEADER+indices
        if palette-subtitle!=len(original)*2 or unpack_from(f'<{len(original)}H',src,subtitle)!=original:
            raise ValueError("Unexpected subtitle map.")
        start=tiles+2+blank*32
        if src[start:start+32]!=bytes(32):
            raise ValueError("Expected an existing transparent tile.")
        pack_into('<15H',out,subtitle+len(SUBTITLE_HEADER)*2,*([blank]*15))
    return bytes(out)

if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
