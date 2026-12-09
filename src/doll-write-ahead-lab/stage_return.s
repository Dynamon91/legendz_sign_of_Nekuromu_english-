@ Test only: Auto-Quest has packed the returned Doll, but has not started the
@ native save. Restore registers before replaying the displaced native call.
stage_return:
    push {r0-r12, lr}
    ldr r5, =0x020361f0
    bl capture_core
    pop {r0-r12, lr}
    mov r0, #0
    mov r1, #0
    ldr r3, =0x080dfb99
    mov lr, pc
    bx r3
    ldr r3, =0x080e35e5
    bx r3
.ltorg
