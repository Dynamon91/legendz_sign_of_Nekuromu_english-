@ Runs only at the verified Reborn native save entry. Keep the existing
@ campaign path on success. Never call it after refusal.
guard:
    push {r0-r12, lr}
    sub sp, sp, #164
    bl 0x094301c4             @ Existing exact starter identity builder.
    cmp r0, #0
    beq continue_native
    ldr r6, =0x020361f0       @ Native encoded payload, before accessory write.
    ldr r0, [r6]
    ldr r7, =0xa8262cdb
    cmp r0, r7
    ldreq r0, [r6, #4]
    cmpeq r0, r7
    bne fail_no_bank
    add r7, sp, #32
    mov r8, #32
pack_record:
    ldr r0, [r6], #4
    str r0, [r7], #4
    subs r8, r8, #1
    bne pack_record
    mov r7, sp
    mov r8, #160
    bl 0x098027d4
    str r0, [sp, #160]
    bl select_for_reborn
    cmp r0, #0
    beq fail_no_bank
    mov r10, sp
    bl 0x0943021c             @ Unique live DQR1 by exact 32-byte identity.
    cmp r0, #1
    beq compare_committed
    cmp r0, #0
    bne fail_bank
    bl find_resume
    cmp r0, #1
    beq program_record
    cmp r0, #0
    bne fail_bank
    ldr r5, =0x0e00d000
    bl 0x098028f4
    cmp r0, #0
    bne program_record
    ldr r5, =0x0e00e000
    bl 0x098028f4
    cmp r0, #0
    beq fail_bank
program_record:
    mov r6, r5
    add r5, r5, #1
    ldr r7, =0x00315251
    mov r8, #3
tag:
    and r11, r7, #255
    bl 0x098027f4
    cmp r0, #0
    beq fail_bank
    add r5, r5, #1
    mov r7, r7, lsr #8
    subs r8, r8, #1
    bne tag
    mov r7, sp
    add r8, sp, #164
body:
    ldrb r11, [r7], #1
    cmp r11, #255
    beq body_step
    bl 0x098027f4
    cmp r0, #0
    beq fail_bank
body_step:
    add r5, r5, #1
    cmp r7, r8
    blo body
    mov r5, r6
    mov r11, #68
    bl 0x098027f4             @ Commit byte last.
    cmp r0, #0
    beq fail_bank
compare_committed:
    @ Reuse only an exact row, not a different result under the same key.
    add r5, r5, #4
    mov r7, sp
    mov r8, #164
compare_body:
    ldrb r0, [r5], #1
    ldrb r6, [r7], #1
    cmp r0, r6
    bne fail_bank
    subs r8, r8, #1
    bne compare_body
    bl 0x098026d8
continue_native:
    add sp, sp, #164
    pop {r0-r12, lr}
    b 0x09802bc4
fail_bank:
    bl 0x098026d8
fail_no_bank:
    b 0x09450000

select_for_reborn:
    push {lr}
    bl 0x09802658             @ Existing TAKA and mirror guard first.
    cmp r0, #0
    bne select_done
    @ A first-ever save may not have a TAKA header. The only other
    @ supported case is a wholly erased lower bank on known 1M flash.
    ldr r3, =0x0e000000
    mov r6, r3
    add r7, r6, #65536
erased_lower:
    ldrb r0, [r6], #1
    cmp r0, #255
    movne r0, #0
    bne select_done
    cmp r6, r7
    blo erased_lower
    ldr r1, =0x0e005555
    ldr r2, =0x0e002aaa
    ldr r4, =0x04000208
    ldrh r9, [r4]
    mov r0, #0
    strh r0, [r4]
    mov r0, #1
    bl 0x098026f0             @ Bank selection; may expand mGBA capacity.
    mov r12, #170
    strb r12, [r1]
    mov r12, #85
    strb r12, [r2]
    mov r12, #144
    strb r12, [r1]
    ldrb r6, [r3]
    ldrb r7, [r3, #1]
    mov r12, #170
    strb r12, [r1]
    mov r12, #85
    strb r12, [r2]
    mov r12, #240
    strb r12, [r1]
    cmp r6, #0x62
    cmpeq r7, #0x13          @ Emulated Sanyo 1M; unknown IDs fail closed.
    moveq r0, #1
    beq select_done
    bl 0x098026d8
    mov r0, #0
select_done:
    pop {lr}
    bx lr

find_resume:
    @ r10 = expected identity + native payload + FNV (164 bytes).
    @ Require a complete recognizable key and exact leading bytes.
    @ A torn, conflicting, or arbitrarily programmed slot is never used.
    push {r6-r8, r11-r12, lr}
    mov r11, #0
    ldr r5, =0x0e00d000
resume_slot:
    ldrb r0, [r5]
    cmp r0, #255
    ldrbeq r0, [r5, #1]
    cmpeq r0, #81
    ldrbeq r0, [r5, #2]
    cmpeq r0, #82
    ldrbeq r0, [r5, #3]
    cmpeq r0, #49
    bne resume_next
    add r6, r5, #4
    mov r7, r10
    mov r8, #32
resume_identity:
    ldrb r0, [r6], #1
    ldrb r12, [r7], #1
    cmp r0, r12
    bne resume_next
    subs r8, r8, #1
    bne resume_identity
    add r8, r10, #164
resume_body:
    cmp r7, r8
    bhs resume_erased
    ldrb r0, [r6]
    ldrb r12, [r7], #1
    cmp r0, r12
    addeq r6, r6, #1
    beq resume_body
    cmp r0, #255
    bne resume_next
resume_erased:
    add r8, r5, #256
resume_padding:
    ldrb r0, [r6], #1
    cmp r0, #255
    bne resume_next
    cmp r6, r8
    blo resume_padding
    cmp r11, #0
    movne r0, #2
    bne resume_done
    mov r11, r5
resume_next:
    add r5, r5, #256
    ldr r0, =0x0e00f000
    cmp r5, r0
    blo resume_slot
    mov r5, r11
    cmp r5, #0
    movne r0, #1
    moveq r0, #0
resume_done:
    pop {r6-r8, r11-r12, lr}
    bx lr
.ltorg
