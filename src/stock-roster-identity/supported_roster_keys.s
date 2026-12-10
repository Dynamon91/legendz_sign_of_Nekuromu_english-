@ Retain the seven independently verified DQR1 keys, but validate game-native
@ actor (+40) and class (+88) together. No new virtual profile or story flag
@ changes. Return zero for unsupported actors and preserve the native path.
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
    ldrh r2, [r0, #88]
    ldrb r1, [r0, #40]
    adr r3, known_pairs
try_pair:
    ldr r7, [r3], #4
    cmp r7, #0
    moveq r0, #0
    bxeq lr
    and r8, r7, #0xff
    cmp r8, r1
    andeq r8, r7, #0xff00
    cmpeq r8, r2, lsl #8
    bne try_pair
    mov r2, r7, lsr #16
    ldr r1, [r0]
    bic r1, r1, #0xff
    bic r1, r1, #0xff00
    orr r1, r1, r2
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
known_pairs:
    .word 0x80000000 @ Hexadragon: class 0, actor 00
    .word 0x8001010a @ Werewolf:   class 1, actor 0a
    .word 0x8003030e @ Griffin:    class 3, actor 0e
    .word 0x8006061e @ Skeleton:   class 6, actor 1e
    .word 0x82560256 @ Harpy:      class 2, actor 56
    .word 0x82180218 @ Mermaid:    class 2, actor 18
    .word 0x8004041f @ Gargoyle:   class 4, actor 1f
    .word 0
.ltorg
