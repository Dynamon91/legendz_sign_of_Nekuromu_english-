@ DQR1 class 2 is shared by Harpy and Mermaid; use distinct actor IDs.
@ Keep older keys for the other tested classes. Never assign old 0x8002
@ to either profile, or make up identifiers for untested class-2 forms.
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
    cmp r2, #0x100
    movhs r0, #0
    bxhs lr
    cmp r2, #2
    bne legacy_tag
    ldrb r2, [r0, #40]     @ Same native actor index used by the game.
    cmp r2, #0x56          @ Harpy
    cmpne r2, #0x18        @ Mermaid
    movne r0, #0
    bxne lr
    orr r2, r2, #0x8200    @ New namespace: 0x8256 / 0x8218.
    b merge_token
legacy_tag:
    orr r2, r2, #0x8000
merge_token:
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
.ltorg
