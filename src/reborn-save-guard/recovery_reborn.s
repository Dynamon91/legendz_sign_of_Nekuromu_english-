@ Entered only after a staged Doll save was refused; the earlier helper
@ has already left the upper flash bank. Do not write to cartridge RAM.
recovery:
    ldr r4, =0x04000000
    mov r0, #0
    add r1, r4, #0x200
    strh r0, [r1, #8]          @ IME
    strh r0, [r1]              @ IE
    mvn r2, #0
    strh r2, [r1, #2]          @ clear pending IF
    strh r0, [r4, #0xba]       @ DMA 0-3
    strh r0, [r4, #0xc6]
    strh r0, [r4, #0xd2]
    strh r0, [r4, #0xde]
    strh r0, [r4, #0x84]       @ mute sound
    str r0, [r4, #0x50]        @ no blending
    strh r0, [r4, #0x54]
    strh r0, [r4, #0x4c]       @ no mosaic
    strh r0, [r4, #0x0c]       @ BG2 control
    mov r1, #0x100
    str r1, [r4, #0x20]        @ BG2PA = 1, BG2PB = 0
    mov r1, #0x01000000
    str r1, [r4, #0x24]        @ BG2PC = 0, BG2PD = 1
    str r0, [r4, #0x28]        @ BG2 X/Y
    str r0, [r4, #0x2c]
    ldr r5, =0x04000130
notice:
    ldr r0, =0x09451000
    bl show
    bl next_key
    cmp r0, #2                 @ A only
    bne notice
confirm:
    ldr r0, =0x09463c00        @ second bitmap
    bl show
    bl next_key
    cmp r0, #2
    bne notice
    @ Never return to the unsaved in-memory Reborn result. The BIOS
    @ resets RAM and enters cartridge ROM, preserving battery flash.
    mov r0, #0x80
    strh r0, [r4]              @ forced blank before reset
    mov r0, #0xff
    swi #0x010000              @ RegisterRamReset
    ldr r1, =0x03007ffa
    mov r0, #0
    strb r0, [r1]              @ SoftReset entry: ROM (not EWRAM)
    swi #0x000000              @ SoftReset
halt:
    b halt                     @ not expected to return

show:
    mov r1, #0x80
    strh r1, [r4]
    ldr r1, =0x06000000
    add r2, r0, #0x12c00
copy_bitmap:
    ldr r3, [r0], #4
    str r3, [r1], #4
    cmp r0, r2
    blo copy_bitmap
    ldr r1, =0x0403            @ Mode 3 + BG2, no other layers
    strh r1, [r4]
    bx lr
next_key:
    @ A/B must both be released after every page change. A held key
    @ cannot confirm its own restart, and a simultaneous chord is ignored.
wait_neutral:
    ldrh r0, [r5]
    and r0, r0, #3
    cmp r0, #3
    bne wait_neutral
wait_press:
    ldrh r0, [r5]
    and r0, r0, #3
    cmp r0, #3
    beq wait_press
    cmp r0, #0
    beq wait_neutral
    bx lr
.ltorg
