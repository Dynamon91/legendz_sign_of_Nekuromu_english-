; Native name editor initialization (080EB68C).
; A fresh virtual Doll has no saved nickname. When the game passes its
; exact four-kana placeholder in that case, feed an English draft instead.
.hword 0xb406 ; push {r1,r2}
ldr r1, =0x020389d8
cmp r0, r1
bne render
ldr r1, =0x0203f800
.hword 0x680a ; ldr r2, [r1]
ldr r1, =0x314c4f44
cmp r1, r2
bne render
ldr r1, =0x00010001
.hword 0x6802 ; ldr r2, [r0]
cmp r1, r2
bne render
.hword 0x6842 ; ldr r2, [r0,#4]
cmp r1, r2
bne render
adds r1, r0, #0
adds r1, #8
ldrh r2, r1
ldr r1, =0x0000ffff
cmp r1, r2
bne render
ldr r1, =0x0203fbd9
movs r2, #8
loop:
ldrb r3, r1
cmp r3, #255
bne render
adds r1, #1
subs r2, #1
bne loop
ldr r0, =0x09788100
render:
.hword 0xbc06 ; pop {r1,r2}
.hword 0xb5f0 ; push {r4-r7,lr}
mov r7, r10
mov r6, r9
mov r5, r8
ldr r3, =0x080eb695
bx r3
.ltorg
