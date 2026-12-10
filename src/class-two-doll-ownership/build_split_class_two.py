#!/usr/bin/env python3
"""Guard the native class-2 collision without changing old non-class-2 keys."""
from hashlib import sha256
from pathlib import Path
import argparse
from keystone import Ks, KS_ARCH_ARM, KS_MODE_ARM

BASE = "74048f07f41e3970dbf2636da3e3712f85b7a88ae69afbd60de1f6c90e6fa5e9"
K = Ks(KS_ARCH_ARM, KS_MODE_ARM)
ORG = 0x09434000
BANK = (ORG - 0x08000000, ORG - 0x08000000 + 0x400)
# Full bank guard is used to layer this on a different lab image.
BANK_SHA = "67e56ced9a1eb67dfe0529706b781ea11d600e0f749e9b9b4f1f8174d27a6923"

def build(src, allow_layer=False):
    if not allow_layer and sha256(src).hexdigest() != BASE:
        raise ValueError("Expected the pinned Wind Lea lab; use --layer only to compose a lab image.")
    start, stop = BANK
    if len(src) != 0x2000000 or sha256(src[start:stop]).hexdigest() != BANK_SHA:
        raise ValueError("Class key bank has unexpected inputs")
    branch = bytes(K.asm(f"b {ORG:#x}", addr=0x094301c4)[0])
    if src[0x14301c4:0x14301c8] != branch:
        raise ValueError("Guard identity branch missing")
    code = bytes(K.asm(Path(__file__).with_name("split_class_two.s").read_text(), addr=ORG)[0])
    assert len(code) < stop - start
    out = bytearray(src)
    out[start:start+len(code)] = code
    return out

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("output", type=Path)
    p.add_argument("--layer", action="store_true")
    args = p.parse_args()
    patched = build(args.source.read_bytes(), args.layer)
    with args.output.open("xb") as f:
        f.write(patched)
    print(sha256(patched).hexdigest())
