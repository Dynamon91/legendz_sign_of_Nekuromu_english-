"""Experimental timestamp-bound Doll stage. Build only for disposable tests."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack
from keystone import Ks, KS_ARCH_ARM, KS_MODE_ARM

HERE = Path(__file__).resolve().parent
BASE = '16dd704240557b5d9001cbbb5a33312b44c89cefcfd01b0146a0d2582210d61e'
ORG = 0x09802400

def one(s,a,b):
    assert s.count(a) == 1, a
    return s.replace(a,b)

def build(src, original_asm):
    assert sha256(src).hexdigest() == BASE
    d = bytearray(src)
    cpu = Ks(KS_ARCH_ARM, KS_MODE_ARM)
    orig = original_asm.read_text()
    old = bytes(cpu.asm('b restore\nb capture\nb reset_settled\n'+orig,addr=ORG)[0])
    mod = one(orig, '    ldr r10, =0x0203874c\n    bl key_ok\n    cmp r0, #0\n    beq write_exit',
                       '''    ldr r5, =0x0203fbc0
    bl capture_core
    b write_exit

capture_core:
    push {r5, lr}
    ldr r10, =0x0203874c
    bl key_ok
    cmp r0, #0
    beq capture_return''')
    mod = one(mod, '    ldr r5, =0x0203fbc0\n    ldrb r0, [r5]', '    ldr r5, [sp, #148]\n    ldrb r0, [r5]')
    mod = one(mod, '    add sp, sp, #144\nwrite_exit:', '    add sp, sp, #148\ncapture_return:\n    pop {r5, lr}\n    bx lr\nwrite_exit:')
    mod = mod.replace('0x31535144', '0x31545144')   # DQT1 for capture/restore only
    mod = one(mod, '    add r5, r5, #12\n    ldr r7, =0x0203fbc0', '    add r5, r5, #16\n    ldr r7, =0x0203fbc0')
    mod = one(mod, '    sub sp, sp, #144', '    sub sp, sp, #148')
    mod = one(mod, '    str r1, [sp, #8]', '    str r1, [sp, #8]\n    ldr r0, [r10, #8]\n    str r0, [sp, #12]')
    mod = one(mod, '    add r6, sp, #12', '    add r6, sp, #16')
    mod = one(mod, '    bl fnv\n    str r0, [sp, #140]', '    mov r8, #140\n    bl fnv_count\n    str r0, [sp, #144]')
    mod = one(mod, '    add r7, sp, #12\n    add r8, r5, #12', '    add r7, sp, #16\n    add r8, r5, #16')
    mod = one(mod, '    add r8, sp, #144','    add r8, sp, #148')
    mod = one(mod, '    sub r5, r5, #144','    sub r5, r5, #148')
    mod = one(mod, '    mov r8, r10\n    mov r12, #8', '''    mov r0, r11, lsr #16
    and r0, r0, #255
    cmp r0, #84
    mov r8, r10
    moveq r12, #12
    movne r12, #8''')
    mod = one(mod, '    push {r6}\n    bl fnv\n    pop {r6}', '''    push {r6}
    mov r0, r11, lsr #16
    and r0, r0, #255
    cmp r0, #84
    moveq r8, #140
    movne r8, #136
    bl fnv_count
    pop {r6}''')
    mod = one(mod, '''fnv:
    @ r7 input; r0 output. r7 ends at checksum.
    ldr r0, =0x811c9dc5
    ldr r12, =0x01000193
    mov r8, #136''','''fnv_count:
    @ r7 input, r8 length; r0 output. r7 ends at checksum.
    ldr r0, =0x811c9dc5
    ldr r12, =0x01000193''')
    mod = one(mod, '''    cmp r0, #81
    ldrbeq r0, [r5, #2]
    cmpeq r0, #83
    ldrbeq r0, [r5, #3]
    cmpeq r0, #49
    bne describe_unknown
    add r7, r5, #4
    bl fnv''','''    cmp r0, #81
    bne describe_unknown
    ldrb r0, [r5, #2]
    cmp r0, #84
    moveq r8, #140
    beq describe_version
    cmp r0, #83
    bne describe_unknown
    mov r8, #136
describe_version:
    ldrb r0, [r5, #3]
    cmp r0, #49
    bne describe_unknown
    add r7, r5, #4
    bl fnv_count''')
    start = mod.index('reset_slot:')
    end = mod.index('    @ Flash may clear', start)
    mod = mod[:start]+'''reset_slot:
    bl describe_slot
    cmp r0, #2
    bne reset_next
'''+mod[end:]
    mod = one(mod, '''    bl find_record
    cmp r0, #0
    beq capture_done
    @ Preserve''','''    bl find_record
    cmp r0, #0
    beq capture_skip
    @ Preserve''')
    mod = one(mod, '''capture_success:
''','''capture_skip:
capture_success:
''')
    mod = one(mod, '''    bne existing_record
    ldr r5, =0x0e00d000''','''    bne existing_record
    mov r0, sp
    bl resume_prefix
    cmp r0, #0
    bne write_record
    ldr r5, =0x0e00d000''')
    asm = 'b restore\nb capture\nb reset_settled\nb stage_return\n'+mod+'\n'+(HERE/'bound_return.s').read_text()
    payload = bytes(cpu.asm(asm,addr=ORG)[0])
    pos = ORG-0x08000000
    assert len(payload) < 0xc00 and d[pos:pos+len(old)] == old
    assert d[pos+len(old):pos+len(payload)] == b'\xff'*(len(payload)-len(old))
    d[pos:pos+len(payload)] = payload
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
