"""Rebase the reviewed lab deltas onto the new English preview."""
from pathlib import Path
from argparse import ArgumentParser
from hashlib import sha256
from build_support_help import BASE_HASH

LAB_HASH='b002a2e71f890af3f794e9cf727244b9c394710c04dfd905aa411babf995d1a2'
ALLOW=((0x126ad4,0x126ad8),(0x125c80,0x125c84),(0x125d3c,0x125d40),
       (0x1800000,0x1801b00))
def merge(base,lab,new):
    if sha256(base).hexdigest()!=BASE_HASH or sha256(lab).hexdigest()!=LAB_HASH:
        raise ValueError('Expected the verified Soul Doll Traits English Preview and its bypass lab.')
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
