#!/usr/bin/env python3
"""Use the existing English move name for V Drive's battle action caption."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

BASE='e3c7c192f017aa3351c75e65a3d7540434b43bd05f62553e05e05b3b207bbb05'
ADDR=0x3bbc8a
NATIVE=(0x80,0x9e,0x7a,0x5a,0xc1,0x6a,0x8f,0x78,0x53,0x80,0xffff)
REFERENCE=0xebf6

def build(src):
    if sha256(src).hexdigest()!=BASE:
        raise ValueError('Expected the verified English battle element chart build.')
    assert unpack_from('<I',src,REFERENCE)==(0x08000000+ADDR,)
    assert src.count((0x08000000+ADDR).to_bytes(4,'little'))==1
    assert unpack_from('<11H',src,ADDR)==NATIVE
    glyphs=[0xb9,0,0xa7,0x2e6,0x2dd,0x2ea,0x2d9,0,0,0,0xffff]  # V Drive; preserve the native ten-glyph animation length
    out=bytearray(src)
    pack_into(f'<{len(glyphs)}H',out,ADDR,*glyphs)
    return bytes(out)

if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
