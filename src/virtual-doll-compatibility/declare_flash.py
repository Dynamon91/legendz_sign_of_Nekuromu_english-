"""Declare the 128 KiB flash size already used by the virtual Doll build."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path

BASE='bb45069c776bddb5062c1d5278d3e6db7d037505c3e4c30717fb0a9540a8ab61'
OFFSET=0xfc6840
OLD=b'FLASH512_V131\0'
NEW=b'FLASH1M_V103\0\0'

def patch(src):
    if sha256(src).hexdigest()!=BASE:
        raise ValueError('Expected the Ruby Crystal Flash Lab ROM')
    assert len(NEW)==len(OLD)
    assert src.count(OLD)==1 and src[OFFSET:OFFSET+len(OLD)]==OLD
    assert b'FLASH1M_' not in src
    assert src[0xac:0xb0]==b'BLVJ'
    return src[:OFFSET]+NEW+src[OFFSET+len(OLD):]

if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args()
    with a.output.open('xb') as f:f.write(patch(a.source.read_bytes()))
