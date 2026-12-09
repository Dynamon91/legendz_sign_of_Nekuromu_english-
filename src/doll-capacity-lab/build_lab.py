"""Build the experimental idle Doll lab. Use only disposable test saves."""
import argparse
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into
from keystone import Ks, KS_ARCH_ARM, KS_MODE_ARM

BASE = 'c920dd0f17700ec2a442685d45842f3331a3cf403f65860e2d7d28c5297f600a'
ORG = 0x09802400


def page(first, second, more=False):
    punctuation = {' ':0, '.':0x2f2, "'":0x2f4}
    words = []
    for line in (first, second):
        assert len(line) <= 20
        for i, c in enumerate(line):
            if c.isupper():
                assert i == 0
                words.append(0xa4+ord(c)-65)
            elif c.islower():
                words.append(0x2d5+ord(c)-97)
            else:
                words.append(punctuation[c])
        words.append(0xfffd)
    words[-1] = 0xfffe
    return pack('<'+'H'*(len(words)+(not more)), *words, *([] if more else [0xffff]))


def build(src):
    assert sha256(src).hexdigest() == BASE
    d = bytearray(src)
    cpu = Ks(KS_ARCH_ARM, KS_MODE_ARM)
    body = Path(__file__).with_name('settled_doll.s').read_text()
    # Fixed dispatch pair avoids depending on assembler symbol exports.
    mode = 'b restore\nb capture\nb reset_settled\n' + body
    payload = bytes(cpu.asm(mode, addr=ORG)[0])
    start = ORG - 0x08000000
    assert len(payload) < 0xc00
    assert d[start:start+len(payload)] == b'\xff'*len(payload)
    d[start:start+len(payload)] = payload
    for where, old, target in [(0x09800034, '6400000a', ORG),
                               (0x0980043c, '6b00000a', ORG+4)]:
        i = where - 0x08000000
        assert d[i:i+4] == bytes.fromhex(old)
        d[i:i+4] = bytes(cpu.asm(f'beq {target:#x}', addr=where)[0])
    # Existing reset writer reached this point only after an exact reset
    # template write and an unmirrored upper bank. Keep that dispatcher.
    where = 0x098010f8
    i = where - 0x08000000
    assert d[i:i+4] == bytes.fromhex('64519fe5')
    d[i:i+4] = bytes(cpu.asm(f'b {ORG+8:#x}', addr=where)[0])
    code = bytes(cpu.asm(Path(__file__).with_name('warning.s').read_text(),
                         addr=0x09803000)[0])
    def fresh(addr, raw):
        assert d[addr:addr+len(raw)] == b'\xff'*len(raw)
        d[addr:addr+len(raw)] = raw
    fresh(0x1803000, code)
    # Only the native save-result call. Do not add code to all dialogue
    # calls: emulator comparison found that can change level-up RNG.
    assert d[0xe34d2:0xe34de] == bytes.fromhex('064a00200121fcf75efb82e0')
    assert d[0xe34ec:0xe34f0] == pack('<I', 0x0864a6dc)
    d[0xe34d2:0xe34d6] = bytes.fromhex('064b1847')   # ldr r3, literal; bx r3
    pack_into('<I', d, 0xe34ec, 0x09803000)
    fresh(0x1797900, pack('<6I', 0, 0x09797930, 0, 0x09797990, 2, 0))
    fresh(0x1797930, page('Game data saved.', 'Doll save failed.', more=True))
    fresh(0x1797990, page('Keep the game on.', 'Doll data at risk.'))
    return d


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('output', type=Path)
    a = p.parse_args()
    patched = build(a.source.read_bytes())
    with a.output.open('xb') as f:
        f.write(patched)
