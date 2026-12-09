@ Test-only. Refuse native save if matching Doll staging failed.
stage_return:
    push {r0-r12, lr}
    ldr r4, =0x0203f83c
    mov r0, #0
    str r0, [r4]
    ldr r5, =0x020361f0
    bl capture_core
    ldr r4, =0x0203f83c
    ldr r0, [r4]
    cmp r0, #0
    bne stage_stopped
    pop {r0-r12, lr}
    mov r0, #0
    mov r1, #0
    ldr r3, =0x080dfb99
    mov lr, pc
    bx r3
    ldr r3, =0x080e35e5
    bx r3
stage_stopped:
    @ Deliberate lab fail-stop. Exit/reopen from battery; no campaign write.
    b stage_stopped

resume_prefix:
    @ r0 -> exact expected 148 byte record. r5/r0 output.
    @ Only resume a positively identified DQT1 prefix for this native attempt.
    @ No erases. Bytes must be identical, then completely erased to slot end.
    push {r6-r8, r10-r12, lr}
    mov r10, r0
    ldr r5, =0x0e00d000
    ldr r11, =0x0e00f000
resume_slot:
    ldrb r0, [r5]
    cmp r0, #255
    bne resume_next
    ldrb r0, [r5, #1]
    cmp r0, #81
    ldrbeq r0, [r5, #2]
    cmpeq r0, #84
    ldrbeq r0, [r5, #3]
    cmpeq r0, #49
    bne resume_next
    mov r6, #4
resume_identify:
    @ Require the complete 12 byte key, including the native return time.
    ldrb r0, [r5, r6]
    ldrb r7, [r10, r6]
    cmp r0, r7
    bne resume_next
    add r6, r6, #1
    cmp r6, #16
    blo resume_identify
resume_match:
    ldrb r0, [r5, r6]
    ldrb r7, [r10, r6]
    cmp r0, r7
    beq resume_more
    cmp r0, #255
    bne resume_next
    b resume_erased
resume_more:
    add r6, r6, #1
    cmp r6, #148
    blo resume_match
resume_erased:
    ldrb r0, [r5, r6]
    cmp r0, #255
    bne resume_next
    add r6, r6, #1
    cmp r6, #256
    blo resume_erased
    mov r0, #1
    b resume_out
resume_next:
    add r5, r5, #256
    cmp r5, r11
    blo resume_slot
    mov r0, #0
resume_out:
    pop {r6-r8, r10-r12, lr}
    bx lr
.ltorg
