#!/usr/bin/env python3
"""Overlay independently tested Delmaiden and rental dialogue changes."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from zlib import crc32
PINS=(
'5843e14ed90c9c24411815870d0e799d77c60f72097f9f9bf16d5f36778e4a19',
'05906dcc1d421564d572f096c822f2d8957c51cf5b3166ac98abb1cb799cfba7',
'976617773142cceb99f37ec692be2a6992313c4f361b5ca77589f38e726f7293',
'e9ee36f657876cc378f5629e884f3b19f8bddbe4a51554427d296b4ba382dd07',
'c9b25a1602663384e9fa5fdbd18e91fd8feec70e24420da5cbf1d54bf80dd630',
)
def main():
    p=ArgumentParser(description=__doc__)
    for name in ('rooth','delmaiden','rentals','dialogue','prior','output'):p.add_argument(name,type=Path)
    a=p.parse_args()
    rooth,town,rental,dialogue,prior=(p.read_bytes() for p in (a.rooth,a.delmaiden,a.rentals,a.dialogue,a.prior))
    if tuple(sha256(d).hexdigest() for d in (rooth,town,rental,dialogue,prior))!=PINS:
        raise ValueError('Provide the exact development inputs.')
    result=bytearray(prior)
    for base,layer in ((rooth,town),(rental,dialogue)):
        for i,(before,after) in enumerate(zip(base,layer,strict=True)):
            if before!=after:
                if result[i] not in (before,after): raise ValueError(f'Conflicting edit at {i:#x}.')
                result[i]=after
    with a.output.open('xb') as f:f.write(result)
    print(sha256(result).hexdigest(),f'{crc32(result):08X}')
if __name__=='__main__':main()
