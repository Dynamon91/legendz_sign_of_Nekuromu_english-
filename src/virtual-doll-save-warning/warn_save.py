"""Virtual Doll: show the result of the flash write, not just the virtual link ACK."""
import argparse
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into

BASE = '0f770955c8c216a21b2445b591c17bc7860e641a798bbe8f7bd4dd4ca7e883c1'
ROM = 0x08000000
# A reserved word in the patch-owned virtual link header, before the 1 KiB buffer.
STATUS = 0x0203f83c
PENDING = 0x51464149
ORIGIN = 0x1802100
ENTER = ORIGIN
COMMIT = ORIGIN + 0x30
DIALOG = ORIGIN + 0x50
DIALOG_CONT = ORIGIN + 0xac
DATA = 0x1797700

def branch(address, target, link=False):
    delta = target - address - 8
    assert delta % 4 == 0 and -0x2000000 <= delta < 0x2000000
    return (0xeb000000 if link else 0xea000000) | ((delta // 4) & 0xffffff)

def text_page(top, bottom, *, more=False):
    # The game's larger first-letter glyph and mixed-case body glyph set.
    def glyph(c, first=False):
        if c.isupper():
            assert first
            return 0xA4 + ord(c) - ord('A')
        if c.islower():
            return 0x2d5 + ord(c) - ord('a')
        return {' ': 0, '.': 0x2f2, "'":0x2f4}[c]
    assert len(top) <= 20 and len(bottom) <= 20
    words = [glyph(c, i == 0) for i, c in enumerate(top)]
    words += [0xfffd] + [glyph(c, i == 0) for i, c in enumerate(bottom)]
    words += [0xfffe] if more else [0xfffe, 0xffff]
    return pack('<' + 'H' * len(words), *words)

def build(src):
    assert sha256(src).hexdigest() == BASE, 'Expected the Safe Rollover build.'
    d = bytearray(src)

    def fresh(addr, data):
        assert d[addr:addr+len(data)] == b'\xff' * len(data)
        d[addr:addr+len(data)] = data

    def words(addr, *data):
        fresh(addr, pack('<' + 'I'*len(data), *data))

    def edit(addr, before, after):
        assert len(before) == len(after) and d[addr:addr+len(before)] == before
        d[addr:addr+len(before)] = after

    # Only relevant when the native metadata describes a new Auto-Quest.
    # Default to failure before touching flash; unsupported bank, no room,
    # and program timeout all retain this marker. Reuse the stock exit paths.
    words(ENTER, 0xe59f000c, 0xe59fc00c, 0xe580c000, 0xe24dd090,
          branch(ENTER+16, 0x1800460), STATUS, PENDING)
    edit(0x180045c, pack('<I',0xe24dd090), pack('<I',branch(0x180045c, ENTER)))

    # Clear marker only after the existing magic-byte writer returned success.
    # Its timeout tail-jumps around this code straight to bank cleanup.
    words(COMMIT, branch(COMMIT,0x18005f8,True),0xe59fc008,0xe3a00000,
          0xe58c0000,branch(COMMIT+16,0x18005c8),STATUS)
    edit(0x18005c4, pack('<I',branch(0x18005c4,0x18005f8,True)),
         pack('<I',branch(0x18005c4,COMMIT)))

    # Decode just the two contextual dialogue-table pointers. Everywhere else
    # tail-call unchanged. r0/r1 and lr stay intact. Thumb prologue is replayed.
    words(DIALOG, 
          0xe59f3034, # ldr r3, =STATUS
          0xe5933000, # ldr r3, [r3]
          0xe59fc030, # ldr r12, =PENDING
          0xe153000c, # cmp r3, r12
          0x1a000004, # bne continue
          0xe59f3028, # ldr r3, =stock result table
          0xe1520003, # cmp r2, r3
          0x059f2024, # ldreq r2, =replacement result table
          0xe59f3024, # ldr r3, =stock power-off table
          0xe1520003, # cmp r2, r3
          0x059f2020, # ldreq r2, =replacement power-off table
          0xe59f3020, # ldr r3, =Thumb displaced prologue
          0xe12fff13, # bx r3
          0xe1a00000, 0xe1a00000, STATUS, PENDING, 0x0864a6dc, ROM+DATA, 0x0864a864, ROM+DATA+0x18, ROM+DIALOG_CONT+1)
    # Thumb push {r4-r7,lr}; mov r4,r1; mov r7,r2; lsl r0,#24; ldr r3; bx r3.
    fresh(DIALOG_CONT, bytes.fromhex('f0b50c1c171c0006004b1847') + pack('<I',0x080dfba1))
    edit(0xdfb98, bytes.fromhex('f0b50c1c171c0006'),
         bytes.fromhex('004b1847') + pack('<I',ROM+DIALOG))

    words(DATA, 0, ROM+DATA+0x30, 0, ROM+DATA+0x90, 2, 0,
          0, ROM+DATA+0xe0, 2, 0)
    fresh(DATA+0x30,text_page('Game data saved.', 'Doll save failed.', more=True))
    fresh(DATA+0x90,text_page('Quest not saved.', "It won't resume."))
    fresh(DATA+0xe0,text_page('Keep the game on.', 'Load your backup.'))
    return d

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('output',type=Path)
    a = p.parse_args()
    with a.output.open('xb') as f:
        f.write(build(a.source.read_bytes()))
