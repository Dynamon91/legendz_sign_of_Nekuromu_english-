#!/usr/bin/env python3
"""Translate only the confirmed Carbuncle and Wisp rental body messages."""
from argparse import ArgumentParser
from pathlib import Path
import struct
from hashlib import sha256
BASE='976617773142cceb99f37ec692be2a6992313c4f361b5ca77589f38e726f7293'
TARGET='e9ee36f657876cc378f5629e884f3b19f8bddbe4a51554427d296b4ba382dd07'
ROM=0x08000000
ROWS=(
 (0xfcf820,0x60d630,0x1fbbdc0,'04004d000000940059002d0000007b007f0061007a000d0029001900c500fdff0300000003002e00c30000004100120016000200020009003d00c300ffff',('Huh? Rent me?', 'Uh... I guess.')),
 (0xfcf7f8,0x60d426,0x1fbbe60,'18000400180004000000940059002d0000007b007f0061007a000c0013002600c400fdff07004d00140000002400080016001000120014000500230003002600c400ffff',('Hey! Rent me!', 'I can help!')),
 (0xfcf7fc,0x60d46a,0x1fbbec0,'2c00c10002000000010028002f0014000300c400fdff9400590000002f002e003e0029002600c600ffff',('Yay! Thanks!', "I'll do my best!")),
 (0xfcf824,0x60d66e,0x1fbbe10,'3d0000003d0003002300c300fdff3c000700290039000900000081007f00900029002600c300ffff',('Th-thanks...', "I'll do my best.")),
)
def build(base):
    if sha256(base).hexdigest()!=BASE: raise ValueError('Expected the verified Nezad rental build.')
    dst=bytearray(base)
    punctuation={' ':0,'?':0xc5,'!':0xc4,'.':0x2f2,"'":0x2f4,'-':0x2f5}
    def code(c):
        if c in punctuation:return punctuation[c]
        if 'A'<=c<='Z':return 0xa4+ord(c)-65
        if 'a'<=c<='z':return 0x2d5+ord(c)-97
        raise ValueError(c)
    for ref,src,out,old,pages in ROWS:
        expected=bytes.fromhex(old)
        if base[src:src+len(expected)]!=expected or struct.unpack_from('<I',base,ref)!=(ROM+src,):
            raise ValueError(f'Native rental message changed at {src:#x}.')
        cells=tuple(map(code,pages[0]))+(0xfffd,)+tuple(map(code,pages[1]))+(0xffff,)
        native_controls=[i for (i,) in struct.iter_unpack('<H',expected) if i>=0xff00]
        if [i for i in cells if i>=0xff00]!=native_controls or max(map(len,pages))>16:
            raise ValueError('Unexpected controls or width.')
        blob=struct.pack('<'+'H'*len(cells),*cells)
        if base[out:out+len(blob)]!=b'\xff'*len(blob):
            raise ValueError(f'Reservation occupied at {out:#x}.')
        dst[out:out+len(blob)]=blob
        struct.pack_into('<I',dst,ref,ROM+out)
    if sha256(dst).hexdigest()!=TARGET: raise ValueError('Wrong rental output.')
    return dst
if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
