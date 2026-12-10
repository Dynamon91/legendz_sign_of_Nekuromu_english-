@ Use the verified native face only in dynamic returning-partner dialogue.
    push {r4, lr}
    movs r2, #0xa0
    lsls r2, r2, #2
    cmp r0, r2
    bne load
    ldr r4, =0x02025dd0
    ldrh r2, [r4, #2]
    movs r3, #250
    lsls r3, r3, #1
    cmp r2, r3                  @ Dynamic partner, not an explicit speaker.
    bne load
    ldr r2, [r4, #16]
    ldr r3, =0x08650000
    cmp r2, r3
    blo load
    adds r3, #0xd0
    cmp r2, r3
    bhs load
    ldr r3, =0x0203b2e0
    ldrh r2, [r3]
    cmp r2, #5
    bne load
    ldr r3, =0x020386ed
    ldrb r2, [r3]
    cmp r2, #1
    bne load
    ldr r3, =0x020389c8
    ldr r2, [r3]
    ldrh r3, [r3]
    cmp r3, #1
    bne load
    ldr r3, =0x02038758
    ldr r3, [r3]
    cmp r2, r3
    bne load
    ldr r3, =0x020389f0
    ldrb r2, [r3]
    cmp r2, #0
    beq load
    cmp r2, #0xbd
    bhi load
    @ The stock map report supplies 0x1f4 + actor for these exact forms.
    @ Verified the six resulting IDs against live native portraits.
    cmp r2, #0x0a               @ Werewolf -> 0x1fe
    beq verified_face
    cmp r2, #0x0e               @ Griffin -> 0x202
    beq verified_face
    cmp r2, #0x18               @ Mermaid -> 0x20c
    beq verified_face
    cmp r2, #0x1e               @ Skeleton -> 0x212
    beq verified_face
    cmp r2, #0x1f               @ Gargoyle -> 0x213
    beq verified_face
    cmp r2, #0x56               @ Harpy -> 0x24a
    beq verified_face
    ldr r4, =0x080adcc9         @ Other forms remain blank, never a guess.
    b invoke
verified_face:
    movs r4, #250
    lsls r4, r4, #1
    adds r0, r2, r4
load:
    ldr r4, =0x080adc29
invoke:
    ldr r1, =0x02025dd6
    ldrh r1, [r1]
    lsls r1, r1, #16
    asrs r1, r1, #16
    movs r2, #0
    movs r3, #0x98
    bl dispatch
    pop {r4}
    pop {r1}
    bx r1
dispatch:
    bx r4
    .ltorg
