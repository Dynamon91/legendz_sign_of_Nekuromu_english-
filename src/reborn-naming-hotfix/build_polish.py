"""Replace the Japanese filler for a fresh virtual Doll nickname."""
from pathlib import Path
import argparse,hashlib,struct
from thumb1 import assemble
BASE_HASH='7e87927cee343e80cb5660cfae8b062fb66b7dce2cabf32d0612bebb587603c4'
HOOK=0xeb68c
CODE=0x1788000
def build(src):
    assert hashlib.sha256(src).hexdigest()==BASE_HASH,'Expected the Giant Crab Display Hotfix'
    path=Path(__file__).with_name('clean_name.asm')
    raw=[];fixes=[];idx=0
    for line in path.read_text().splitlines():
        p=line.split(';',1)[0].strip()
        if p and p!='.ltorg' and not p.endswith(':'):
            if p.startswith('.hword'):
                fixes.append((idx,int(p.split()[1],16)));p='mov r8, r8'
            idx+=2
        raw.append(p)
    code=bytearray(assemble('\n'.join(raw),0x8000000+CODE))
    for off,value in fixes:struct.pack_into('<H',code,off,value)
    assert src[HOOK:HOOK+8]==bytes.fromhex('f0b557464e464546')
    assert src[CODE:CODE+len(code)]==b'\xff'*len(code)
    data=bytearray(src)
    data[HOOK:HOOK+8]=struct.pack('<HHI',0x4b00,0x4718,0x08000000+CODE+1)
    data[CODE:CODE+len(code)]=code
    assert len(code)<0x100 and src[CODE+0x100:CODE+0x10a]==b"\xff"*10
    data[CODE+0x100:CODE+0x10a]=struct.pack("<5H",0xa4,0x2e0,0x2e0,0x2ed,0xffff)
    return data
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    opt=p.parse_args()
    with opt.output.open('xb') as f:f.write(build(opt.source.read_bytes()))
