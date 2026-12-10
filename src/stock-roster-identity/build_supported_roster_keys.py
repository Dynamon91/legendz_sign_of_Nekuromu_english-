#!/usr/bin/env python3
"""Preserve seven proven Reborn identities and decline unverified native pairs."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from keystone import Ks, KS_ARCH_ARM, KS_MODE_ARM

BASE='ebd020abce30d6264b54dde0dac2e97768a218a986121e829420ca60ed56efd3'
BANK='737a4ca90c8d5f3bd4f72205f6d692141ddb450a80a80d2e39d5473abd59700d'
ORG=0x09434000

def build(src,allow_layer=False):
    if not allow_layer and sha256(src).hexdigest()!=BASE:
        raise ValueError('Expected pinned roster-final build')
    o=ORG-0x08000000
    if len(src)!=0x2000000 or sha256(src[o:o+0x400]).hexdigest()!=BANK:
        raise ValueError('Unexpected Reborn identity bank')
    ks=Ks(KS_ARCH_ARM,KS_MODE_ARM)
    gate=bytes(ks.asm(f'b {ORG:#x}',addr=0x094301c4)[0])
    if src[0x14301c4:0x14301c8]!=gate:
        raise ValueError('Unexpected shared Reborn identity entry hook')
    asm=Path(__file__).with_name('supported_roster_keys.s').read_text()
    code=bytes(ks.asm(asm,addr=ORG)[0])
    assert len(code)<0x400
    patched=bytearray(src)
    patched[o:o+len(code)]=code
    return patched

if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('output',type=Path)
    p.add_argument('--layer',action='store_true')
    a=p.parse_args()
    patched=build(a.source.read_bytes(),a.layer)
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
