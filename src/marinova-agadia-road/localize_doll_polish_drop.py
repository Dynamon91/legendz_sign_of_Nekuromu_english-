#!/usr/bin/env python3
"""Use the battle font for the native Doll Polish drop, not for field chests."""
from argparse import ArgumentParser
import struct
from hashlib import sha256
from pathlib import Path

BASE='11720ca8528ff2ed11776375640d794f92e0bdaea383cb013eb96dcfe46b40f9'
TARGET='925deeb31ba4c6c50741ed1ee087b848333b32be709b72991f98b8f62c1c535d'

def build_polish(src):
    if sha256(src).hexdigest()!=BASE:
        raise ValueError('Expected the verified item ticker ROM.')
    d=bytearray(src)
    def blank(at,payload):
        assert d[at:at+len(payload)]==b'\xff'*len(payload)
        d[at:at+len(payload)]=payload
    txt,row,loc=0x1e96420,0x1e99580,0x1e99500
    codes={c:i for i,c in enumerate(' !-DEFLSWacdefghiklnoprtuwTmsy',0x305)}
    codes['P']=0x326
    blank(txt,struct.pack('<12H',*(codes[c] for c in 'Doll Polish'),0xffff))
    n=0x151d474
    assert d[n:n+4]==bytes.fromhex('02b11d08')
    blank(row,struct.pack('<I',0x08000000+txt)+d[n+4:n+20])
    # cmp r0,#57; fall through only if the active formatter string in r8
    # is exactly the original native battle reward script. Otherwise call the old hook.
    words=(0x2839,0xd105,0x4641,0x4a03,0x4291,0xd101,0x4802,0x4770,0x4b02,0x4718)
    blank(loc,struct.pack('<10HIII',*words,0x083371ba,0x08000000+row,0x09e99001))
    assert d[0x108d00:0x108d08]==bytes.fromhex('004b18470190e909')
    struct.pack_into('<I',d,0x108d04,0x08000000+loc+1)
    assert sha256(d).hexdigest()==TARGET
    return d

if __name__=='__main__':
    a=ArgumentParser(description=__doc__)
    a.add_argument('source',type=Path);a.add_argument('output',type=Path);p=a.parse_args()
    d=build_polish(p.source.read_bytes())
    with p.output.open('xb') as f:f.write(d)
    print(sha256(d).hexdigest())
