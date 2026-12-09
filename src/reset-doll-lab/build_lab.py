"""Build the experimental idle Doll lab. Use only disposable test saves."""
import argparse
from hashlib import sha256
from pathlib import Path
from keystone import Ks, KS_ARCH_ARM, KS_MODE_ARM

BASE = 'c920dd0f17700ec2a442685d45842f3331a3cf403f65860e2d7d28c5297f600a'
ORG = 0x09802400


def build(src):
    assert sha256(src).hexdigest() == BASE
    d = bytearray(src)
    cpu = Ks(KS_ARCH_ARM, KS_MODE_ARM)
    body = Path(__file__).with_name('settled_doll.s').read_text()
    # Fixed dispatch pair avoids depending on assembler symbol exports.
    mode = 'b restore\nb capture\nb reset_settled\n' + body
    payload = bytes(cpu.asm(mode, addr=ORG)[0])
    start = ORG - 0x08000000
    assert len(payload) < 0x800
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
    return d


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('output', type=Path)
    a = p.parse_args()
    patched = build(a.source.read_bytes())
    with a.output.open('xb') as f:
        f.write(patched)
