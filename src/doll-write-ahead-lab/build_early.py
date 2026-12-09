"""Experimental single-return write-ahead lab. Never use on a primary save."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack
from keystone import Ks, KS_ARCH_ARM, KS_MODE_ARM

HERE = Path(__file__).resolve().parent
BASE = '16dd704240557b5d9001cbbb5a33312b44c89cefcfd01b0146a0d2582210d61e'
ORG = 0x09802400

def replace_once(s, a, b):
    if s.count(a) != 1:
        raise ValueError(f'Expected a single {a!r}')
    return s.replace(a,b)

def build(src, original_asm):
    assert sha256(src).hexdigest() == BASE
    d = bytearray(src)
    cpu = Ks(KS_ARCH_ARM, KS_MODE_ARM)
    orig = original_asm.read_text()
    old = bytes(cpu.asm('b restore\nb capture\nb reset_settled\n'+orig,addr=ORG)[0])
    mod = replace_once(orig, '    ldr r10, =0x0203874c\n    bl key_ok\n    cmp r0, #0\n    beq write_exit',
                       '''    ldr r5, =0x0203fbc0
    bl capture_core
    b write_exit

capture_core:
    push {r5, lr}
    ldr r10, =0x0203874c
    bl key_ok
    cmp r0, #0
    beq capture_return''')
    mod = replace_once(mod, '    ldr r5, =0x0203fbc0\n    ldrb r0, [r5]', '    ldr r5, [sp, #144]\n    ldrb r0, [r5]')
    mod = replace_once(mod, '    add sp, sp, #144\nwrite_exit:', '    add sp, sp, #144\ncapture_return:\n    pop {r5, lr}\n    bx lr\nwrite_exit:')
    asm = 'b restore\nb capture\nb reset_settled\nb stage_return\n'+mod+'\n'+(HERE/'stage_return.s').read_text()
    payload = bytes(cpu.asm(asm,addr=ORG)[0])
    pos = ORG-0x08000000
    assert len(payload) < 0xc00 and d[pos:pos+len(old)] == old
    assert d[pos+len(old):pos+len(payload)] == b'\xff'*(len(payload)-len(old))
    d[pos:pos+len(payload)] = payload
    # Thumb PC at 0x080e309a is word-aligned 0x080e309c; slot literal is 0x080e30a0.
    # Preserve r2 (native dialogue pointer); resume via the ARM/Thumb thunk.
    pos = 0x0e309a
    assert d[pos:pos+10] == bytes.fromhex('00200021fcf77bfd9fe2')
    d[pos:pos+10] = bytes.fromhex('014b1847c046') + pack('<I', ORG+12)
    return d

if __name__ == '__main__':
    p = ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('assembly',type=Path)
    p.add_argument('output',type=Path)
    a=p.parse_args()
    with a.output.open('xb') as f:
        f.write(build(a.source.read_bytes(),a.assembly))
