    @ Called only by the native campaign-save result block at 080e34d2.
    @ Replay its arguments and return to the original branch after dialogue.
    mov r0, #0
    mov r1, #1
    ldr r2, =0x0864a6dc
    ldr r3, =0x0203f83c
    ldr r12, [r3]
    ldr r3, =0x53464149
    cmp r12, r3
    bne normal
    ldr r2, =0x09797900
    ldr r3, =0x0203f83c
    mov r12, #0
    str r12, [r3]
normal:
    ldr lr, =0x080e34dd
    ldr pc, =0x09802150
.ltorg
