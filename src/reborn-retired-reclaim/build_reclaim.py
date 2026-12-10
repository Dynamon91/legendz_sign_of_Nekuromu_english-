#!/usr/bin/env python3
"""Add reclaim of fully retired Reborn journal sectors, on the pinned lab."""
import argparse
from hashlib import sha256
from pathlib import Path
from keystone import Ks, KS_ARCH_ARM, KS_MODE_ARM

BASE = "a22b24df8ad98f6714d6bb20845fc2fc750824a4b7195dac2c6bcfa1c856a857"
ORG = 0x09432000
ROM = 0x08000000
NEEDLE = """    ldr r5, =0x0e00e000
    bl 0x098028f4
    cmp r0, #0
    beq fail_bank
program_record:
"""
REPLACE = """    ldr r5, =0x0e00e000
    bl 0x098028f4
    cmp r0, #0
    bne program_record
    @ Prefer append/resume. Erase only after neither sector can append.
    ldr r5, =0x0e00d000
    bl reclaim_retired_only
    cmp r0, #1
    beq program_record
    cmp r0, #2
    beq fail_bank          @ An erase was attempted; do not try a second one.
    ldr r5, =0x0e00e000
    bl reclaim_retired_only
    cmp r0, #1
    bne fail_bank
program_record:
"""
HELPER = """
reclaim_retired_only:
    @ Same IRQ-masked bank selection as guard. No concurrent Flash writes.
    @ Check every record with the existing checksum and padding verifier.
    @ Only whole erased slots (1) and positively validated tombstones (3)
    @ qualify. No active, partial, corrupt, or unfamiliar record can pass.
    push {r5, r10, r11, lr}
    add r10, r5, #4096
    mov r11, #0
retired_scan:
    bl 0x09802948
    cmp r0, #3
    moveq r11, #1
    beq retired_next
    cmp r0, #1
    bne retired_refused
retired_next:
    add r5, r5, #256
    cmp r5, r10
    blo retired_scan
    cmp r11, #0
    beq retired_refused
    pop {r5, r10, r11, lr}
    @ Reuse the stock lab's second check, operation timeout, and whole
    @ sector erase verification. Bound on r5: only D or E can reach it.
    b 0x09802a08
retired_refused:
    mov r0, #0
    pop {r5, r10, r11, lr}
    bx lr
.ltorg
"""


def build(src, source):
    if sha256(src).hexdigest() != BASE:
        raise ValueError("Expected the pinned guarded Reborn lab.")
    if source.count(NEEDLE) != 1:
        raise ValueError("Unexpected guarded Reborn assembly.")
    cpu = Ks(KS_ARCH_ARM, KS_MODE_ARM)
    old = bytes(cpu.asm(source, addr=ORG)[0])
    # Keep one literal pool at the end. Keystone miscomputes absolute
    # ARM branches in a second block placed after an earlier .ltorg.
    changed = source.replace(NEEDLE, REPLACE)
    assert changed.count(".ltorg") == 1 and changed.rstrip().endswith(".ltorg")
    new = bytes(cpu.asm(changed.replace(".ltorg", HELPER), addr=ORG)[0])
    def branch_targets(blob):
        for i in range(0, len(blob), 4):
            w = int.from_bytes(blob[i:i+4], "little")
            if w >> 24 in (0xea, 0xeb):
                delta = (w & 0x00ffffff) << 2
                if delta & 0x02000000:
                    delta -= 0x04000000
                yield ORG+i+8+delta
    targets=set(branch_targets(new))
    assert {0x09802948,0x09802a08,0x09802bc4,0x09450000} <= targets
    off = ORG-ROM
    if src[off:off+len(old)] != old:
        raise ValueError("The supplied guard source does not match the ROM.")
    assert len(new)<0x1000 and src[off+len(old):off+len(new)] == b"\xff"*(len(new)-len(old))
    return src[:off]+new+src[off+len(new):]


if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path)
    p.add_argument("guard_source",type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes(),a.guard_source.read_text())
    with a.output.open("xb") as f:
        f.write(patched)
    print(sha256(patched).hexdigest())
