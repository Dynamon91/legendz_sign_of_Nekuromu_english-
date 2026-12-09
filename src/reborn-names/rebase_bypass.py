"""Rebase the reviewed lab deltas onto the new English preview."""
from pathlib import Path
from argparse import ArgumentParser
from hashlib import sha256
from build_reborn import BASE_HASH

LAB_HASH='44f5cdd851160f8b6b2a7aaa4f152553b083c9cedb2bf8906e1ae76f4f4483a5'
ALLOW=((0x126ad4,0x126ad8),(0x125c80,0x125c84),(0x125d3c,0x125d40),
       (0x1800000,0x1801b00))
def merge(base,lab,new):
    if sha256(base).hexdigest()!=BASE_HASH or sha256(lab).hexdigest()!=LAB_HASH:
        raise ValueError('Expected the verified Reborn Naming Hotfix preview and Reborn Naming Hotfix bypass lab.')
    if len(new)!=len(base):
        raise ValueError('Invalid target length.')
    out=bytearray(new)
    for i,(before,after) in enumerate(zip(base,lab)):
        if before!=after:
            if not any(a<=i<b for a,b in ALLOW) or new[i]!=before:
                raise ValueError(f'Unexpected overlap at {i:#x}.')
            out[i]=after
    return out

if __name__=='__main__':
    p=ArgumentParser()
    for x in ('base','lab','new','output'):p.add_argument(x,type=Path)
    p=p.parse_args()
    with p.output.open('xb') as f:f.write(merge(*(x.read_bytes() for x in (p.base,p.lab,p.new))))
