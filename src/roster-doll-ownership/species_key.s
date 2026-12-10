@ Substitute the constant first-slot token with a tagged native species.
@ Record layout, native nickname/owner bytes, RNG serial and checksum
@ are unchanged. Untagged legacy records are never selected by this key.
identity:
    ldr r0, =0x0203874c
    ldm r0, {r1-r3}
    orr r0, r1, r2
    orrs r0, r0, r3
    movne r0, #0
    bxne lr
    ldr r0, =0x020389c8
    ldrh r1, [r0]
    cmp r1, #1
    movne r0, #0
    bxne lr
    ldrh r2, [r0, #88]     @ Saved creature index (observed across cold boots).
    cmp r2, #0x100
    movhs r0, #0
    bxhs lr
    ldr r1, [r0]
    bic r1, r1, #0xff
    bic r1, r1, #0xff00
    orr r1, r1, r2
    orr r1, r1, #0x8000
    str r1, [sp, #16]
    add r0, r0, #16
    ldm r0, {r1-r3,r7}
    stmia sp, {r1-r3,r7}
    ldr r0, =0x020363c8
    ldm r0, {r1-r3}
    add r0, sp, #20
    stmia r0, {r1-r3}
    mov r0, #1
    bx lr
.ltorg
