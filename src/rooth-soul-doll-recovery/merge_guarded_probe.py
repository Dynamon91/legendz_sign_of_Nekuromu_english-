#!/usr/bin/env python3
"""Overlay independently verified guarded starter features on the exact campaign build."""
import argparse
from hashlib import sha256
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('preview',type=Path);p.add_argument('guarded',type=Path)
p.add_argument('woods_flash',type=Path);p.add_argument('output',type=Path)
a=p.parse_args()
pins=['efd5c65c1829ee0fdbec50372d699f35480d6d83dbbb570555555d4ded43f6e2','a22b24df8ad98f6714d6bb20845fc2fc750824a4b7195dac2c6bcfa1c856a857','7619effbe3435d211a211e98031ee63d34422aeaca48a673da5b5c5785c8d658']
src=[f.read_bytes() for f in (a.preview,a.guarded,a.woods_flash)]
for blob,pin in zip(src,pins):
    assert len(blob)==0x2000000 and sha256(blob).hexdigest()==pin
base,guarded,current=src
result=bytearray(current); edits=0
for pos,(old,new) in enumerate(zip(base,guarded,strict=True)):
    if old!=new:
        if result[pos] not in (old,new):
            raise ValueError(f'Guarded source conflicts at {pos:#x}')
        result[pos]=new
        edits+=1
with a.output.open('xb') as f:f.write(result)
print(edits,sha256(result).hexdigest())
