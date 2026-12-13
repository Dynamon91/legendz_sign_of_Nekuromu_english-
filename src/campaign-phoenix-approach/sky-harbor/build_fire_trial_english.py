#!/usr/bin/env python3
"""Combine the two separately guarded Fire Trial text corrections."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import localize_command_hexa
import localize_crit_rate

def build(source):
    menu=localize_command_hexa.build(source)
    battle=localize_crit_rate.build(source)
    result=bytearray(battle)
    for i,(before,after) in enumerate(zip(source,menu,strict=True)):
        if before!=after:
            if result[i]!=before:
                raise ValueError(f'Builder overlap at {i:#x}.')
            result[i]=after
    return result

if __name__ == '__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:
        f.write(patched)
    print(sha256(patched).hexdigest())
