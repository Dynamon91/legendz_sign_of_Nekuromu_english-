@ Keep the native report nameplate; omit an incorrect Hexadragon face
@ only for the dynamic returning-partner dialogue.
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
    ldr r4, =0x080adcc9        @ Native no-portrait transition.
    b invoke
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
