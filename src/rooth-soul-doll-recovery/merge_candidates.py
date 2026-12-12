#!/usr/bin/env python3
"""Combine independently tested route, rental and virtual Doll development changes."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
PINS=(
'a0c3ef00f252ed5ec943411a834422359c54edc2c1e1c60ada191d9eb093ac60',
'5843e14ed90c9c24411815870d0e799d77c60f72097f9f9bf16d5f36778e4a19',
'976617773142cceb99f37ec692be2a6992313c4f361b5ca77589f38e726f7293',
'e1ac0397a7f0dc3958277d32c9df6fe05bd7ee12b71bd889967b1844a369e8b5',
)
if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    for name in ('woods','route','rentals','doll','output'):p.add_argument(name,type=Path)
    a=p.parse_args()
    base,route,rental,doll=(p.read_bytes() for p in (a.woods,a.route,a.rentals,a.doll))
    if tuple(sha256(d).hexdigest() for d in (base,route,rental,doll))!=PINS:
        raise ValueError('Provide the exact development inputs.')
    result=bytearray(doll)
    for layer in (route,rental):
        for i,(before,after) in enumerate(zip(base,layer,strict=True)):
            if before!=after:
                if result[i] not in (before,after): raise ValueError(f'Conflicting edit at {i:#x}.')
                result[i]=after
    with a.output.open('xb') as f:f.write(result)
    print(sha256(result).hexdigest())
