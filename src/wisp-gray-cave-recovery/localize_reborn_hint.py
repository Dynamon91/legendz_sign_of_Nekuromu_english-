#!/usr/bin/env python3
"""Translate the post-battle Reborn hint, preserving its cells and controls."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, unpack_from
from letters import panel

BASE='4eff8e37996e32ca8cd0433d74ba1380b69a8bca423e0a26bc93e3ca4be86284'
ROW=0x33775e
OLD=bytes.fromhex(
    '0100100027000c0002007d0086002d0000001b002700220002001000200010000200fdff'
    '79009400c1007f000c00130000007d0086002d00050042000400150007004e00c400feff'
    '16011a001600320027002a00150006004d001000c600ffff')
ATLAS=(0x1c00000,0x1e00000)
LINES=('A new move!','Reborn to learn it!',"Let's try it!")

def build(src,font):
    if sha256(src).hexdigest()!=BASE:
        raise ValueError('Expected the verified Wisp reward candidate.')
    assert src[ROW:ROW+len(OLD)]==OLD
    assert unpack_from('<2I',src,0xfcf69c)==tuple(0x08000000+x for x in ATLAS)
    out=bytearray(src)
    available=iter(i for i in range(0xa400,0xaaaa)
                   if all(src[a+i*48:a+(i+1)*48]==b'\xff'*48 for a in ATLAS))
    reused={}
    def write_line(text,n):
        for pair in panel(text,n,font,size=13):
            if pair[0]==b'\x33'*48:
                yield 0
                continue
            if pair not in reused:
                i=next(available)
                reused[pair]=i
                for a, raw in zip(ATLAS,pair):
                    out[a+48*i:a+48*(i+1)]=raw
            yield reused[pair]
    words=[]
    for text,n,end in zip(LINES,(17,17,11),(0xfffd,0xfffe,0xffff)):
        words.extend(write_line(text,n))
        words.append(end)
    encoded=pack(f'<{len(words)}H',*words)
    assert len(encoded)==len(OLD)
    out[ROW:ROW+len(encoded)]=encoded
    return bytes(out)

if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--font',required=True,type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes(),a.font)
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
