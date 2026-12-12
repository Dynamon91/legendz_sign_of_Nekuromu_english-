#!/usr/bin/env python3
"""Init mGBA's detected Flash 1M by selecting bank 1, then bank 0, without writing save data."""
import argparse
from hashlib import sha256
from pathlib import Path
from struct import pack, unpack_from

ROM=0x08000000
ALLOWED_HEADERS = {b'FLASH1M_V103\0\0'}
STUB = (
    0xe92d000f,  # push {r0-r3}
    0xe59f004c,  # ldr r0, [pc, #76] -> Flash unlock 5555
    0xe59f104c,  # ldr r1, [pc, #76] -> Flash unlock 2aaa
    0xe59f204c,  # ldr r2, [pc, #76] -> Flash bank data address
    0xe3a030aa,  # mov r3, #0xaa
    0xe5c03000,  # strb r3, [r0]
    0xe3a03055,
    0xe5c13000,
    0xe3a030b0,
    0xe5c03000,
    0xe3a03001,
    0xe5c23000,
    0xe3a030aa,
    0xe5c03000,
    0xe3a03055,
    0xe5c13000,
    0xe3a030b0,
    0xe5c03000,
    0xe3a03000,
    0xe5c23000,
    0xe8bd000f,  # pop {r0-r3}
)

def branch(pos, dst):
    d=dst-pos-8
    if d%4 or not -0x2000000<=d<0x2000000:
        raise ValueError('Branch target out of bounds')
    return 0xea000000|((d//4)&0xffffff)

def build(src, off):
    if len(src)!=0x2000000 or src[0xac:0xb0]!=b'BLVJ':
        raise ValueError('Expected expanded BLVJ ROM')
    if src[0xfc6840:0xfc684e] not in ALLOWED_HEADERS:
        raise ValueError('Expected existing validated FLASH1M declaration')
    native,=unpack_from('<I',src,0)
    if native>>24!=0xea:
        raise ValueError('Expected ROM entry to be an ARM unconditional branch')
    native_target=ROM+8+(((native&0xffffff)^0x800000)-0x800000)*4
    if not ROM+0xc0<=native_target<ROM+len(src):
        raise ValueError('Unexpected native entry target')
    code=pack('<25I',*STUB,branch(ROM+off+84,native_target),0x0e005555,0x0e002aaa,0x0e000000)
    if not 0x1000000<=off<=len(src)-0x100 or len(set(src[off:off+0x100]))!=1 or src[off] not in (0xff,0):
        raise ValueError('Reserved trampoline range is not uniformly blank')
    return pack('<I',branch(ROM,ROM+off))+src[4:off]+code+src[off+len(code):]

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--expected-sha',required=True)
    p.add_argument('--offset',default='0x1fff000')
    a=p.parse_args()
    src=a.source.read_bytes()
    if sha256(src).hexdigest()!=a.expected_sha: raise SystemExit('Unexpected source SHA-256')
    built=build(src,int(a.offset,0))
    with a.output.open('xb') as f:f.write(built)
    print(sha256(built).hexdigest())
