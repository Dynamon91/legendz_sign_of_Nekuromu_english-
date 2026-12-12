; BLVJ Woods prototype, before any native initialization.
; Accompanying Python builder pins the source SHA and confirms free space.
.gba
.arm
.definelabel NativeEntry, 0x080000c0
.org 0x08000000
    b boot_flash_probe
.org 0x09feb000
boot_flash_probe:
    stmfd sp!, {r0-r3}
    ldr r0, =(0x0e005555)
    ldr r1, =(0x0e002aaa)
    ldr r2, =(0x0e000000)
    ; AA/55/B0 bank-select only; no A0 program or 80 erase.
    mov r3, 0xaa
    strb r3, [r0]
    mov r3, 0x55
    strb r3, [r1]
    mov r3, 0xb0
    strb r3, [r0]
    mov r3, 1
    strb r3, [r2]
    mov r3, 0xaa
    strb r3, [r0]
    mov r3, 0x55
    strb r3, [r1]
    mov r3, 0xb0
    strb r3, [r0]
    mov r3, 0
    strb r3, [r2]
    ldmfd sp!, {r0-r3}
    b NativeEntry
.pool
