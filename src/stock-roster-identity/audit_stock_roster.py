#!/usr/bin/env python3
"""Read the pinned Japanese cartridge's native accessory/Reborn tables."""
from argparse import ArgumentParser
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
import struct
SHA='aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556'
DIRECT=0x64970c
REGIONAL=0x649870
ATTR=0x3c0e40

def audit(b):
    if sha256(b).hexdigest()!=SHA:
        raise ValueError('Expected original BLVJ rev0 cartridge dump')
    rows=defaultdict(list)
    for n in range(89):
        item,f,r,pad=struct.unpack_from('<BBBB',b,DIRECT+n*4)
        if item==0xff:
            assert n==88 and r==0x28  # default/sentinel, not a Doll ID.
            continue
        assert pad==0
        rows[r].append((item,None))
    for n in range(17):
        item,f,r,pad,t,tail=struct.unpack_from('<BBBBHH',b,REGIONAL+n*8)
        assert pad==tail==0
        rows[r].append((item,t%1000))
    assert len({id for values in rows.values() for id in values})==105
    assert len(rows)==82
    forms=defaultdict(list)
    print('reborn_row\tactor\tactor_meta\tclass\taccessory[@region]')
    for r,accessories in sorted(rows.items()):
        pos=ATTR+44*r
        a,m=b[pos:pos+2]
        c=b[pos+22]
        forms[c,a,m].append(r)
        aliases=', '.join(f'{item:02x}'+('' if reg is None else f'@{reg}') for item,reg in accessories)
        print(f'{r:02x}\t{a:02x}\t{m:02x}\t{c:02x}\t{aliases}')
    class_counts=defaultdict(int)
    for (c,a,m),v in forms.items():
        class_counts[c]+=len(v)
        if len(v)>1:
            print(f'# Colliding (class, actor, actor_meta) ({c:02x}, {a:02x}, {m:02x}): '+', '.join(f'{x:02x}' for x in v))
    print('# 105 selector entries = 88 direct accessory IDs and 17 regional ID/region pairs; 82 Reborn rows.')
    print('# Class sizes: '+', '.join(f'{k:02x}:{v}' for k,v in sorted(class_counts.items())))

if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('rom',type=Path)
    audit(p.parse_args().rom.read_bytes())
