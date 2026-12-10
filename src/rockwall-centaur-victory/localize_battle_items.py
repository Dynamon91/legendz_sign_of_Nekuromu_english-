#!/usr/bin/env python3
"""Reuse compact English field names only in the native battle Items list."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

BASE_HASH='51a8dbdd7181918c794c2ae68ce46fadaa698832f4ef727384f3647818c47c8f'
ROM=0x08000000
REF=0x107128
STOCK=0x1ddd90
FIELD=0x1706800
FIELD_REF=0xc3af0
OUT_TABLE=0x1fa0000
COUNT=64
ROW=20
TICKS=8  # Battle name cursor-to-quantity width: eight 8-pixel cells.


def build(src, verify_hash=True):
    if verify_hash and sha256(src).hexdigest()!=BASE_HASH:
        raise ValueError('Expected the verified Rockwall/Temple checkpoint ROM.')
    def check(predicate, message):
        if not predicate:
            raise ValueError(message)
    def get(off): return unpack_from('<I',src,off)[0]
    check(get(REF)==ROM+STOCK,'Unexpected battle item list table reference.')
    check(get(FIELD_REF)==ROM+FIELD,'Unexpected English field item list.')
    length=COUNT*ROW
    check(src[OUT_TABLE:OUT_TABLE+length]==b'\xff'*length,
          'Battle item table allocation is occupied.')
    native=src[STOCK:STOCK+length]
    table=bytearray(native)
    n=0
    for i in range(COUNT):
        at=i*ROW
        # The existing field table changed display pointers only. Reuse
        # its name, but keep battle description, effect, type, and amount data.
        check(src[FIELD+at+8:FIELD+at+ROW]==native[at+8:at+ROW],
              f'Unexpected field/runtime row relationship at item {i}.')
        target=get(FIELD+at)
        if target==get(STOCK+at):
            continue
        name=target-ROM
        check(any(a<=name<b for a,b in ((0x1706000,0x1706800),(0x1790000,0x1790c00))),
              f'English item {i} does not point to a known name pool.')
        codes=unpack_from('<9H',src,name)
        check(0xffff in codes[1:] and codes.index(0xffff)<=TICKS,
              f'Item {i} is not a valid single battle label.')
        check(all(x==0 or 0x2a0<=x<0x17a0 for x in codes[:codes.index(0xffff)]),
              f'Item {i} contains codes not meant for Compact English.')
        pack_into('<I',table,at,target)
        n+=1
    check(n==59,'Expected 59 localized regular item names.')
    check(all(table[i*ROW+4:(i+1)*ROW]==native[i*ROW+4:(i+1)*ROW] for i in range(COUNT)),
          'An item description or native metadata was changed.')
    out=bytearray(src)
    out[OUT_TABLE:OUT_TABLE+length]=table
    pack_into('<I',out,REF,ROM+OUT_TABLE)
    return out


if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
