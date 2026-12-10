#!/usr/bin/env python3
"""Localize Chimera's Fire Crystal reward in battle text only."""
from argparse import ArgumentParser
import struct
from hashlib import sha256
from pathlib import Path
BASE='0fa53c0b6cb53a20b4253f2c758f58ef22535e1cb807e6d71bb1588952c9e77c'
ROM=0x08000000
LOC=0x1e99500
DOLL=0x1e99580
NEW_ROW=0x1e995a0
NEW_TEXT=0x1e96550
def build(src):
    if sha256(src).hexdigest()!=BASE:
        raise ValueError('Expected the verified Agadia stat and Chief build.')
    d=bytearray(src)
    def blank(at,payload):
        assert d[at:at+len(payload)]==b'\xff'*len(payload)
        d[at:at+len(payload)]=payload
    codes={c:i for i,c in enumerate(' !-DEFLSWacdefghiklnoprtuwTmsy',0x305)}
    codes['C']=0xa6 # existing uppercase C in the battle font
    label='Fire Crystal'
    blank(NEW_TEXT,struct.pack('<%dH'%(len(label)+1),*(codes[c] for c in label),0xffff))
    slot=0x151d244
    assert d[slot:slot+4]==struct.pack('<I',ROM+0x1da758)
    assert src[0x1da758:0x1da768]==bytes.fromhex('6c0019000d0002000c0050000300ffff')
    blank(NEW_ROW,struct.pack('<I',ROM+NEW_TEXT)+d[slot+4:slot+20])
    # r8 must name the original battle Found script. Every other context,
    # including field chests, continues through the old guarded helper.
    old=struct.pack('<10HIII',0x2839,0xd105,0x4641,0x4a03,0x4291,0xd101,0x4802,0x4770,0x4b02,0x4718,0x083371ba,ROM+DOLL,0x09e99001)
    assert src[0x108d04:0x108d08]==struct.pack('<I',ROM+LOC+1)
    words=(0x2839,0xd001,0x281d,0xd109,0x4641,0x4a05,0x4291,0xd105,
           0x281d,0xd001,0x4803,0x4770,0x4803,0x4770,0x4b03,0x4718)
    body=struct.pack('<16HIIII',*words,0x083371ba,ROM+DOLL,ROM+NEW_ROW,0x09e99001)
    assert d[LOC:LOC+len(body)]==old+b'\xff'*(len(body)-len(old))
    d[LOC:LOC+len(body)]=body
    return d

if __name__=='__main__':
    a=ArgumentParser(description=__doc__)
    a.add_argument('source',type=Path);a.add_argument('output',type=Path);p=a.parse_args()
    d=build(p.source.read_bytes())
    with p.output.open('xb') as f:f.write(d)
    print(sha256(d).hexdigest())
