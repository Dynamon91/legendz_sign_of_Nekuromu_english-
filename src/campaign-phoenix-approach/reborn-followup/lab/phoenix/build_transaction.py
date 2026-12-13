#!/usr/bin/env python3
"""Build a guarded, disposable follow-up Reborn experiment, not a release."""
from hashlib import sha256
from pathlib import Path
import argparse
from keystone import Ks,KS_ARCH_ARM,KS_MODE_ARM

BASE="34b331af19ba4601eee32d8486909ee666b307e0ecc73d1135aa590e39bc4a57"
ORIGIN=0x09434000

def build(source):
    if sha256(source).hexdigest()!=BASE:
        raise ValueError("Wrong pinned campaign ROM.")
    ks=Ks(KS_ARCH_ARM,KS_MODE_ARM)
    def assemble(s,a): return bytes(ks.asm(s,addr=a)[0])
    out=bytearray(source)
    def write(addr,old,new):
        idx=addr-0x08000000
        assert source[idx:idx+len(new)]==old
        out[idx:idx+len(new)]=new
    block=assemble(Path(__file__).with_name("transaction.s").read_text(),ORIGIN)
    assert len(block)<0x1000
    write(ORIGIN,b"\xff"*len(block),block)
    write(0x09802bc4,bytes.fromhex("ff5f2de9"),assemble(f"b {ORIGIN:#x}",0x09802bc4))
    write(0x09802448,bytes.fromhex("b00000eb"),assemble(f"bl {ORIGIN+4:#x}",0x09802448))
    return out

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    o=build(a.source.read_bytes())
    with a.output.open("xb") as f: f.write(o)
    print(sha256(o).hexdigest())
