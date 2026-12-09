@ ARM7TDMI, two entry points called by the existing Flash Lab hooks.
@ Experimental: two 4 KiB sectors on the upper flash bank.
@ This does not change the active-quest journal or native ownership rules.

restore:
    @ Called only for a blank 128-byte Doll read with no active quest.
    ldr r0, [sp, #48]
    ldr r1, =0x080d6b35
    cmp r0, r1
    bne read_exit
    ldr r10, =0x0203874c
    bl key_ok
    cmp r0, #0
    beq read_exit
    bl select_bank
    cmp r0, #0
    beq read_exit
    ldr r0, =0x31535144    @ DQS1, distinct from DQM\x02 departure
    ldr r5, =0x0e00d000
    ldr r6, =0x0e00f000
    bl find_record
    cmp r0, #0
    beq restore_done
    add r5, r5, #12
    ldr r7, =0x0203fbc0
    mov r8, #128
restore_copy:
    ldrb r0, [r5], #1
    strb r0, [r7], #1
    subs r8, r8, #1
    bne restore_copy
restore_done:
    bl leave_bank
read_exit:
    b 0x098001cc

capture:
    @ Native write already ran. Only the return path writes from 020361f0.
    ldr r0, [sp]
    ldr r1, =0x020361f0
    cmp r0, r1
    bne write_exit
    ldr r0, [sp, #48]
    ldr r1, =0x080d6b59
    cmp r0, r1
    bne write_exit
    ldr r10, =0x0203874c
    bl key_ok
    cmp r0, #0
    beq write_exit       @ fresh Reborn also shares this native write
    ldr r3, =0x0203f83c
    ldr r0, =0x53464149
    str r0, [r3]          @ default to warning until a quest record is safe
    sub sp, sp, #144
    ldr r0, =0x31535144
    str r0, [sp]
    ldm r10, {r0, r1}
    str r0, [sp, #4]
    str r1, [sp, #8]
    ldr r5, =0x0203fbc0
    ldrb r0, [r5]
    cmp r0, #255
    beq capture_release
    mov r7, #128
    add r6, sp, #12
capture_copy:
    ldrb r0, [r5], #1
    strb r0, [r6], #1
    subs r7, r7, #1
    bne capture_copy
    add r7, sp, #4
    bl fnv
    str r0, [sp, #140]
    bl select_bank
    cmp r0, #0
    beq capture_release
    @ Never create an idle record without a valid matching departure.
    ldr r0, =0x024d5144
    ldr r5, =0x0e00b000
    ldr r6, =0x0e00d000
    bl find_record
    cmp r0, #0
    beq capture_done
    @ Preserve already published records. No duplicates or in-place updates.
    ldr r0, =0x31535144
    ldr r5, =0x0e00d000
    ldr r6, =0x0e00f000
    bl find_record
    cmp r0, #0
    bne existing_record
    ldr r5, =0x0e00d000
    bl sector_free
    cmp r0, #0
    bne write_record
    ldr r5, =0x0e00e000
    bl sector_free
    cmp r0, #0
    bne write_record
    ldr r5, =0x0e00d000
    bl reclaim_sector
    cmp r0, #1
    beq write_record
    cmp r0, #2
    beq capture_done
    ldr r5, =0x0e00e000
    bl reclaim_sector
    cmp r0, #1
    bne capture_done
    b write_record
existing_record:
    add r7, sp, #12
    add r8, r5, #12
    mov r6, #128
existing_byte:
    ldrb r0, [r7], #1
    ldrb r12, [r8], #1
    cmp r0, r12
    bne capture_done
    subs r6, r6, #1
    bne existing_byte
    b capture_success
write_record:
    @ Program all metadata and payload first, then commit with the first byte.
    add r7, sp, #1
    add r8, sp, #144
    add r5, r5, #1
record_byte:
    ldrb r11, [r7], #1
    cmp r11, #255
    beq record_next
    bl program_byte
    cmp r0, #0
    beq capture_done
record_next:
    add r5, r5, #1
    cmp r7, r8
    blo record_byte
    sub r5, r5, #144
    mov r11, #68
    bl program_byte
    cmp r0, #0
    beq capture_done
capture_success:
    ldr r12, =0x0203f83c
    mov r0, #0
    str r0, [r12]
capture_done:
    bl leave_bank
capture_release:
    add sp, sp, #144
write_exit:
    b 0x098005f0

key_ok:
    ldm r10, {r0, r1}
    cmp r0, #0
    cmpne r1, r0
    movhi r0, #1
    movls r0, #0
    bx lr

select_bank:
    @ Same TAKA and bank-switch guard used by the existing Flash Lab.
    push {lr}
    ldr r3, =0x0e000000
    bl is_taka
    cmp r0, #0
    beq selected
    ldr r1, =0x0e005555
    ldr r2, =0x0e002aaa
    ldr r4, =0x04000208
    ldrh r9, [r4]
    mov r0, #0
    strh r0, [r4]
    mov r0, #1
    bl bank_command
    bl is_taka
    cmp r0, #0
    moveq r0, #1
    beq selected
    bl leave_bank
    mov r0, #0
selected:
    pop {lr}
    bx lr

is_taka:
    ldrb r0, [r3]
    cmp r0, #84
    ldrbeq r0, [r3, #1]
    cmpeq r0, #65
    ldrbeq r0, [r3, #2]
    cmpeq r0, #75
    ldrbeq r0, [r3, #3]
    cmpeq r0, #65
    moveq r0, #1
    movne r0, #0
    bx lr

leave_bank:
    push {lr}
    mov r0, #0
    bl bank_command
    strh r9, [r4]
    pop {lr}
    bx lr

bank_command:
    mov r12, #170
    strb r12, [r1]
    mov r12, #85
    strb r12, [r2]
    mov r12, #176
    strb r12, [r1]
    strb r0, [r3]
    bx lr

find_record:
    @ r0 magic, r5 start, r6 exclusive end, r10 candidate campaign key.
    @ Returns r0=1 and r5=slot only when checksum and complete key match.
    push {r6, r7, r8, r11, lr}
    mov r11, r0
find_loop:
    mov r7, r5
    mov r8, r11
    mov r12, #4
find_magic:
    ldrb r0, [r7], #1
    and lr, r8, #255
    cmp r0, lr
    bne find_next
    mov r8, r8, lsr #8
    subs r12, r12, #1
    bne find_magic
    mov r8, r10
    mov r12, #8
find_key:
    ldrb r0, [r7], #1
    ldrb lr, [r8], #1
    cmp r0, lr
    bne find_next
    subs r12, r12, #1
    bne find_key
    add r7, r5, #4
    push {r6}
    bl fnv
    pop {r6}
    mov r12, #4
find_sum:
    ldrb r8, [r7], #1
    and lr, r0, #255
    cmp r8, lr
    bne find_next
    mov r0, r0, lsr #8
    subs r12, r12, #1
    bne find_sum
    mov r0, #1
    b find_exit
find_next:
    add r5, r5, #256
    cmp r5, r6
    blo find_loop
    mov r0, #0
find_exit:
    pop {r6, r7, r8, r11, lr}
    bx lr

fnv:
    @ r7 input; r0 output. r7 ends at checksum.
    ldr r0, =0x811c9dc5
    ldr r12, =0x01000193
    mov r8, #136
hash_byte:
    ldrb r6, [r7], #1
    eor r6, r0, r6
    mul r0, r6, r12
    subs r8, r8, #1
    bne hash_byte
    bx lr

program_byte:
    mov r12, #170
    strb r12, [r1]
    mov r12, #85
    strb r12, [r2]
    mov r12, #160
    strb r12, [r1]
    strb r11, [r5]
    mov r12, #0x200000
program_wait:
    ldrb r0, [r5]
    cmp r0, r11
    moveq r0, #1
    bxeq lr
    subs r12, r12, #1
    bne program_wait
    mov r0, #0
    bx lr
.ltorg

reset_settled:
    @ Reached only on the already-recognized native blank-template write.
    @ Bank 1 is selected and IRQs are masked by the original reset routine.
    @ Do not erase a sector; invalidate only individually recognized records.
    push {r0, r5, r6, r7, r8, r10, r11, r12, lr}
    ldr r5, =0x0e00d000
    ldr r10, =0x0e00f000
reset_slot:
    ldrb r0, [r5]
    cmp r0, #68
    ldrbeq r0, [r5, #1]
    bne reset_next
    cmp r0, #81
    ldrbeq r0, [r5, #2]
    cmpeq r0, #83
    ldrbeq r0, [r5, #3]
    cmpeq r0, #49
    bne reset_next
    add r7, r5, #144
    add r8, r5, #256
reset_padding:
    ldrb r0, [r7], #1
    cmp r0, #255
    bne reset_next
    cmp r7, r8
    blo reset_padding
    add r7, r5, #4
    bl fnv
    mov r8, #4
reset_sum:
    ldrb r6, [r7], #1
    and r12, r0, #255
    cmp r6, r12
    bne reset_next
    mov r0, r0, lsr #8
    subs r8, r8, #1
    bne reset_sum
    @ Flash may clear bits without an erase. 0x44 -> 0x00 is one-way.
    mov r11, #0
    bl program_byte
reset_next:
    add r5, r5, #256
    cmp r5, r10
    blo reset_slot
    pop {r0, r5, r6, r7, r8, r10, r11, r12, lr}
    ldr r5, =0x0e00b000   @ displaced load; preserve original DQM reset
    ldr pc, =0x098010fc
.ltorg

@ For a freshly validated namespace, find an erased slot. Never add data
@ to a sector with unknown layout, even if it has a partially empty tail.
sector_free:
    push {r5, r10, r11, lr}
    mov r11, #0
    add r10, r5, #4096
free_scan:
    bl describe_slot
    cmp r0, #0
    beq free_fail
    cmp r0, #1
    bne free_next
    cmp r11, #0
    moveq r11, r5
free_next:
    add r5, r5, #256
    cmp r5, r10
    blo free_scan
    cmp r11, #0
    beq free_fail
    @ Return chosen position in r5 without clobbering the caller stack.
    str r11, [sp]
    mov r0, #1
    b free_return
free_fail:
    mov r0, #0
free_return:
    pop {r5, r10, r11, lr}
    bx lr

describe_slot:
    @ r5 slot pointer; r0: unknown=0, erased=1, live=2, reset=3.
    @ r6-r8/r12 scratch. Exact tag, checksum, and padding on known data.
    push {r11, lr}
    ldrb r0, [r5]
    cmp r0, #255
    beq check_erased_slot
    cmp r0, #68
    moveq r11, #2
    beq check_tag
    cmp r0, #0
    movne r0, #0
    bne describe_return
    mov r11, #3
check_tag:
    ldrb r0, [r5, #1]
    cmp r0, #81
    ldrbeq r0, [r5, #2]
    cmpeq r0, #83
    ldrbeq r0, [r5, #3]
    cmpeq r0, #49
    bne describe_unknown
    add r7, r5, #4
    bl fnv
    mov r8, #4
describe_checksum:
    ldrb r6, [r7], #1
    and r12, r0, #255
    cmp r6, r12
    bne describe_unknown
    mov r0, r0, lsr #8
    subs r8, r8, #1
    bne describe_checksum
    b describe_padding
check_erased_slot:
    mov r11, #1
    mov r7, r5
describe_padding:
    add r8, r5, #256
describe_byte:
    ldrb r0, [r7], #1
    cmp r0, #255
    bne describe_unknown
    cmp r7, r8
    blo describe_byte
    mov r0, r11
    b describe_return
describe_unknown:
    mov r0, #0
describe_return:
    pop {r11, lr}
    bx lr

reclaim_sector:
    @ No erases until every slot was checked. Retain everything reachable
    @ from either native lower-bank copy or from the current in-memory key.
    @ r0 result: 1 erased, 0 protected, 2 ambiguous bank/erase failure.
    push {r5, r10, lr}
    add r10, r5, #4096
candidate_loop:
    bl describe_slot
    cmp r0, #0
    beq candidate_protected
    cmp r0, #2
    bne candidate_next
    bl key_is_retained
    cmp r0, #0
    bne candidate_finish      @ returns 1 for pinned, 2 for bank failure
candidate_next:
    add r5, r5, #256
    cmp r5, r10
    blo candidate_loop
    ldr r5, [sp]
    mov r0, #170
    strb r0, [r1]
    mov r0, #85
    strb r0, [r2]
    mov r0, #128
    strb r0, [r1]
    mov r0, #170
    strb r0, [r1]
    mov r0, #85
    strb r0, [r2]
    mov r0, #48
    strb r0, [r5]
    mov r8, #0x300000
candidate_wait:
    ldrb r0, [r5]
    cmp r0, #255
    beq candidate_verify_start
    subs r8, r8, #1
    bne candidate_wait
    mov r0, #240
    strb r0, [r3]
    b candidate_error
candidate_verify_start:
    mov r7, r5
candidate_verify:
    ldrb r0, [r7], #1
    cmp r0, #255
    bne candidate_error
    cmp r7, r10
    blo candidate_verify
    mov r0, #1
    b candidate_return
candidate_finish:
    cmp r0, #2
    beq candidate_error
candidate_protected:
    mov r0, #0
    b candidate_return
candidate_error:
    mov r0, #2
candidate_return:
    pop {r5, r10, lr}
    bx lr

key_is_retained:
    @ Copy key out of byte-wide flash before switching. Calls the earlier
    @ journal's bytewise scanner with the key at [sp], inclusive 0..fff8.
    push {r4, r5, r6, r7, r8, r10, r11, lr}
    sub sp, sp, #8
    add r6, r5, #4
    mov r7, sp
    mov r8, #8
key_copy_bytes:
    ldrb r0, [r6], #1
    strb r0, [r7], #1
    subs r8, r8, #1
    bne key_copy_bytes
    ldr r6, =0x0203874c
    ldr r7, [sp]
    ldr r8, [r6]
    cmp r7, r8
    ldreq r7, [sp, #4]
    ldreq r8, [r6, #4]
    cmpeq r7, r8
    moveq r0, #1
    beq retained_return
    mov r0, #0
    bl bank_command
    bl is_taka
    cmp r0, #0
    moveq r5, #2
    beq restore_candidate_bank
    mov r8, r3
    ldr r4, =0x0e00fff9
    ldr r12, =0x09801d58
    mov lr, pc
    bx r12
    mov r5, r0
restore_candidate_bank:
    mov r0, #1
    bl bank_command
    bl is_taka
    cmp r0, #0
    movne r0, #2
    bne retained_return
    movs r0, r5
    bne retained_return
    @ Also respect references outside our journals in the expanded bank,
    @ e.g. metadata from a future compatible version. Keep bank 1 selected.
    mov r8, r3
    ldr r4, =0x0e00aff9
    ldr r12, =0x09801d58
    mov lr, pc
    bx r12
    cmp r0, #0
    bne retained_return
    ldr r8, =0x0e00f000
    ldr r4, =0x0e00fff9
    ldr r12, =0x09801d58
    mov lr, pc
    bx r12
retained_return:
    add sp, sp, #8
    pop {r4, r5, r6, r7, r8, r10, r11, lr}
    bx lr
.ltorg
