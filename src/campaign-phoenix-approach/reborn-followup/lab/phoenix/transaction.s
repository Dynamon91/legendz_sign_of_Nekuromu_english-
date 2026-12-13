@ Diagnostic follow-up Reborn transaction for the exact BLVJ dev build.
@ One fresh sector only: never erase. Not ready for existing player saves.
@ DQU1 record: tag, historical quest key, 2 native witnesses, native
@ encoded link payload, FNV-1a, erased padding. Byte 0 published last.
@ The native lower save follows successful staging, as for quest payout.
    b stage
    b restore

stage:
    push {r0-r12,lr}
    ldr r0, =0x02026c60
    ldrb r0, [r0]
    cmp r0,#1
    bne vanilla_stage
    ldr r0, =0x020386ed
    ldrb r0,[r0]
    cmp r0,#0
    bne vanilla_stage
    ldr r10, =0x0203874c
    bl 0x09802640                 @ zero time key: original first Reborn.
    cmp r0,#0
    beq vanilla_stage
    ldr r0, =0x0203630b
    ldrb r0,[r0]
    cmp r0,#8                    @ witness verified on this exact test path.
    bne vanilla_stage
    ldr r0, =0x02038a32
    ldrb r0,[r0]
    cmp r0,#24                   @ second verified fixture, later in the same route.
    cmpne r0,#25                 @ exact known witnesses only; not a generic ID.
    bne vanilla_stage
    mov r6,r0
    sub sp,sp,#156
    ldr r10, =0x0203874c
    ldm r10,{r0-r2}
    stmia sp,{r0-r2}
    mov r0,#8
    mov r1,r6
    str r0,[sp,#12]
    str r1,[sp,#16]
    ldr r5, =0x020361f0
    ldr r0,[r5]
    ldr r1,[r5,#4]
    ldr r2, =0xa8262cdb
    cmp r0,r2
    cmpeq r1,r2
    bne fail_no_bank
    add r7,sp,#20
    mov r8,#32
stage_copy:
    ldr r0,[r5],#4
    str r0,[r7],#4
    subs r8,r8,#1
    bne stage_copy
    mov r7,sp
    mov r8,#148
    bl 0x098027d4
    str r0,[sp,#148]
    bl 0x09802658
    cmp r0,#0
    beq fail_no_bank
    ldr r10, =0x0203874c
    ldr r0, =0x31545144
    ldr r5, =0x0e00d000
    ldr r6, =0x0e00f000
    bl 0x09802710                 @ existing valid, exact DQT1 binding.
    cmp r0,#0
    beq fail_bank
    add r5,r5,#16
    ldr r7, =0x0203fbc0
    mov r8,#128
old_link:
    ldrb r0,[r5],#1
    ldrb r12,[r7],#1
    cmp r0,r12
    bne fail_bank
    subs r8,r8,#1
    bne old_link
    ldr r6, =0x0e00e000
    mov r5,r6
    add r8,r6,#4096
erased:
    ldrb r0,[r5],#1
    cmp r0,#255
    bne fail_bank
    cmp r5,r8
    blo erased
    add r5,r6,#1
    ldr r7, =0x00315551
    mov r8,#3
write_tag:
    and r11,r7,#255
    bl 0x098027f4
    cmp r0,#0
    beq fail_bank
    add r5,r5,#1
    mov r7,r7,lsr #8
    subs r8,r8,#1
    bne write_tag
    mov r7,sp
    add r8,sp,#152
write_body:
    ldrb r11,[r7],#1
    cmp r11,#255
    beq body_step
    bl 0x098027f4
    cmp r0,#0
    beq fail_bank
body_step:
    add r5,r5,#1
    cmp r7,r8
    blo write_body
    mov r5,r6
    mov r11,#68
    bl 0x098027f4
    cmp r0,#0
    beq fail_bank
    bl 0x098026d8
    add sp,sp,#156
    ldr r0, =0x0203f83c
    mov r1,#0
    str r1,[r0]
    b 0x09802bec
fail_bank:
    bl 0x098026d8
fail_no_bank:
    add sp,sp,#156
    b 0x09802c0c                  @ existing safe warning (stack unchanged).
vanilla_stage:
    b 0x09802bc8

restore:
    @ This replaces the existing find_record call, while bank 1 is active.
    @ Its DQT1 result is still mandatory. Reset tombstones therefore reject
    @ the lab overlay. An older campaign without the new witnesses reads
    @ its unmodified DQT1, even after an interrupted upper staging write.
    push {lr}
    bl 0x09802710
    cmp r0,#0
    beq return_from_restore
    push {r0,r5,r6,r7,r8,r10-r12}
    ldr r5, =0x0e00e000
    ldr r6, =0x31555144
    mov r7,#4
    mov r8,r5
check_tag:
    ldrb r0,[r8],#1
    and r12,r6,#255
    cmp r0,r12
    bne fallback
    mov r6,r6,lsr #8
    subs r7,r7,#1
    bne check_tag
    ldr r10, =0x0203874c
    mov r7,#12
check_key:
    ldrb r0,[r8],#1
    ldrb r12,[r10],#1
    cmp r0,r12
    bne fallback
    subs r7,r7,#1
    bne check_key
    ldr r0, =0x0203630b
    ldrb r0,[r0]
    ldrb r12,[r8]
    cmp r0,r12
    bne fallback
    ldr r0, =0x02038a32
    ldrb r0,[r0]
    ldrb r12,[r8,#4]
    cmp r0,r12
    bne fallback
    ldr r0, =0x020386ed
    ldrb r0,[r0]
    cmp r0,#0
    bne fallback
    add r7,r5,#4
    mov r8,#148
    bl 0x098027d4
    mov r8,#4
check_sum:
    ldrb r6,[r7],#1
    and r12,r0,#255
    cmp r6,r12
    bne fallback
    mov r0,r0,lsr #8
    subs r8,r8,#1
    bne check_sum
    add r8,r5,#256
check_padding:
    ldrb r0,[r7],#1
    cmp r0,#255
    bne fallback
    cmp r7,r8
    blo check_padding
    add r5,r5,#8                  @ original caller adds 16; payload at 24.
    str r5,[sp,#4]
fallback:
    pop {r0,r5,r6,r7,r8,r10-r12}
return_from_restore:
    pop {lr}
    bx lr
.ltorg
