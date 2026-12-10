@ ARM7TDMI. Build only on the exact timestamp-bound diary lab.
@ DQR1: magic, 32 byte hatch identity, 128 native encoded Doll bytes,
@ FNV-1a of identity + Doll, erased padding in the same 256B slot format.
    b starter_read
    b starter_write
    b describe_starter
    b pin_starter

starter_read:
    ldr r0, [sp, #48]
    ldr r1, =0x080d6b35
    cmp r0, r1
    bne 0x09802410
    push {r0-r12, lr}
    sub sp, sp, #32
    bl starter_identity
    cmp r0, #0
    beq read_release
    ldr r7, =0x0203fbc0
    mov r8, #128
blank_link:
    ldrb r0, [r7], #1
    cmp r0, #255
    bne read_release
    subs r8, r8, #1
    bne blank_link
    bl 0x09802658
    cmp r0, #0
    beq read_release
    mov r10, sp
    bl find_starter
    cmp r0, #1
    bne read_unbank
    add r5, r5, #36
    ldr r7, =0x0203fbc0
    mov r8, #128
restore_loop:
    ldrb r0, [r5], #1
    strb r0, [r7], #1
    subs r8, r8, #1
    bne restore_loop
read_unbank:
    bl 0x098026d8
read_release:
    add sp, sp, #32
    pop {r0-r12, lr}
    b 0x09802410

starter_write:
    ldr r0, [sp, #48]
    ldr r1, =0x080d6b59
    cmp r0, r1
    bne 0x09802478
    ldr r0, [sp]
    ldr r1, =0x020361f0
    cmp r0, r1
    bne 0x09802478
    push {r0-r12, lr}
    sub sp, sp, #164
    bl starter_identity
    cmp r0, #0
    beq write_release
    ldr r6, =0x0203fbc0
    ldr r0, [r6]
    ldr r7, =0xa8262cdb
    cmp r0, r7
    ldreq r0, [r6, #4]
    cmpeq r0, r7
    bne write_release
    add r7, sp, #32
    mov r8, #32
capture_loop:
    ldr r0, [r6], #4
    str r0, [r7], #4
    subs r8, r8, #1
    bne capture_loop
    mov r7, sp
    mov r8, #160
    bl 0x098027d4
    str r0, [sp, #160]
    bl 0x09802658
    cmp r0, #0
    beq write_release
    mov r10, sp
    bl find_starter
    @ Never replace a live same-key record or write on ambiguity.
    cmp r0, #0
    bne write_unbank
    ldr r5, =0x0e00d000
    bl 0x098028f4
    cmp r0, #0
    bne write_body
    ldr r5, =0x0e00e000
    bl 0x098028f4
    cmp r0, #0
    beq write_unbank
write_body:
    @ Retain all other records, use only a wholly blank slot, no erase.
    mov r6, r5
    add r5, r5, #1
    ldr r7, =0x00315251
    mov r8, #3
tag_loop:
    and r11, r7, #255
    bl 0x098027f4
    cmp r0, #0
    beq write_unbank
    add r5, r5, #1
    mov r7, r7, lsr #8
    subs r8, r8, #1
    bne tag_loop
    mov r7, sp
    add r8, sp, #164
body_loop:
    ldrb r11, [r7], #1
    cmp r11, #255
    beq body_next
    bl 0x098027f4
    cmp r0, #0
    beq write_unbank
body_next:
    add r5, r5, #1
    cmp r7, r8
    blo body_loop
    mov r5, r6
    mov r11, #68
    bl 0x098027f4
write_unbank:
    bl 0x098026d8
write_release:
    add sp, sp, #164
    pop {r0-r12, lr}
    b 0x09802478

starter_identity:
    @ All-zero time key is required. No fallback on pending/later quests.
    ldr r0, =0x0203874c
    ldm r0, {r1-r3}
    orr r0, r1, r2
    orrs r0, r0, r3
    movne r0, #0
    bxne lr
    ldr r0, =0x020389c8
    ldrh r1, [r0]
    cmp r1, #1                @ tested starter Hexadragon only
    movne r0, #0
    bxne lr
    ldr r1, [r0]
    str r1, [sp, #16]          @ native Doll identity
    add r0, r0, #16
    ldm r0, {r1-r3,r7}
    stmia sp, {r1-r3,r7}       @ exact 16 bytes of native nickname field
    ldr r0, =0x020363c8
    ldm r0, {r1-r3}
    add r0, sp, #20
    stmia r0, {r1-r3}          @ exact 12 bytes of owner field
    mov r0, #1
    bx lr

find_starter:
    @ r10=identity. Return 0=none, 1=one exact live row, 2=ambiguous.
    push {r6-r8, r11, lr}
    mov r11, #0
    ldr r5, =0x0e00d000
scan:
    ldrb r0, [r5]
    cmp r0, #68
    ldrbeq r0, [r5, #2]
    cmpeq r0, #82
    bne scan_next
    bl describe_starter
    cmp r0, #2
    bne scan_next
    add r7, r5, #4
    mov r8, #0
key_loop:
    ldrb r0, [r7], #1
    ldrb r6, [r10, r8]
    cmp r0, r6
    bne scan_next
    add r8, r8, #1
    cmp r8, #32
    blo key_loop
    cmp r11, #0
    movne r0, #2
    bne scan_done
    mov r11, r5
scan_next:
    add r5, r5, #256
    ldr r0, =0x0e00f000
    cmp r5, r0
    blo scan
    mov r5, r11
    cmp r5, #0
    movne r0, #1
    moveq r0, #0
scan_done:
    pop {r6-r8, r11, lr}
    bx lr

describe_starter:
    @ Shim for the existing flash classifier, including the Reset caller.
    ldrb r0, [r5, #2]
    cmp r0, #82
    bne stock_descriptor
    push {r11, lr}
    ldrb r0, [r5]
    cmp r0, #68
    moveq r11, #2
    beq format_check
    cmp r0, #0
    movne r0, #0
    bne describe_return
    mov r11, #3
format_check:
    ldrb r0, [r5, #1]
    cmp r0, #81
    ldrbeq r0, [r5, #3]
    cmpeq r0, #49
    bne unknown
    add r7, r5, #4
    mov r8, #160
    bl 0x098027d4
    mov r8, #4
checksum_loop:
    ldrb r6, [r7], #1
    and r12, r0, #255
    cmp r6, r12
    bne unknown
    mov r0, r0, lsr #8
    subs r8, r8, #1
    bne checksum_loop
    add r8, r5, #256
padding_loop:
    ldrb r0, [r7], #1
    cmp r0, #255
    bne unknown
    cmp r7, r8
    blo padding_loop
    mov r0, r11
    b describe_return
unknown:
    mov r0, #0
describe_return:
    pop {r11, lr}
    bx lr
stock_descriptor:
    push {r11, lr}           @ exact displaced instruction
    b 0x0980294c

pin_starter:
    @ The normal DQS/DQT reference scan only knows 8-byte quest keys.
    @ Always protect committed DQR rows from automatic reclamation.
    ldrb r0, [r5, #2]
    cmp r0, #82
    moveq r0, #1
    bxeq lr
    push {r4-r8, r10-r11, lr} @ exact displaced instruction
    b 0x09802ad4
.ltorg
