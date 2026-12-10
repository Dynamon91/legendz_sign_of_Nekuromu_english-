@ Thumb / ARM7TDMI. r0/r1/r2 are the stock renderer's inputs.
@ For the post-reward transition, preserve explicit IDs and physical-Doll mode.
    push {r4, lr}
    movs r3, #0
    cmp r0, #0
    bne stock
    cmp r2, #0
    bne stock
    ldr r4, =0x0203b2e0       @ Native scene mode: Auto-Quest report.
    ldrh r4, [r4]
    cmp r4, #5
    bne stock
    ldr r4, =0x020386ed       @ Active Auto-Quest flag.
    ldrb r4, [r4]
    cmp r4, #1
    bne stock
    ldr r4, =0x020389c8       @ First-slot Doll record.
    ldr r3, [r4]
    ldr r4, =0x02038758       @ Doll token attached to the active quest.
    ldr r4, [r4]
    cmp r3, r4
    bne default_flags
    lsls r3, r3, #16
    lsrs r3, r3, #16
    cmp r3, #1
    bne default_flags
    ldr r4, =0x020389f0       @ Same actor byte and variant flags as diary.
    ldrb r3, [r4]
    cmp r3, #0
    beq default_flags
    cmp r3, #0xbd             @ Ordinary native creature actor table.
    bhi default_flags
    movs r0, r3
    ldrb r3, [r4, #1]
    b stock
default_flags:
    movs r3, #0
stock:
    ldr r4, =0x080f8799       @ Native selector via a Thumb indirect call.
    bl call_r4
    lsls r0, r0, #16         @ Displaced native sign extension.
    asrs r0, r0, #16
    pop {r4}
    pop {r1}
    bx r1
call_r4:
    bx r4
    .ltorg
