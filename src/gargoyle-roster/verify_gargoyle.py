"""Verify native Gargoyle gates, cold restore, no deductions and settled reward."""
from pathlib import Path
import argparse
import struct
from hashlib import sha256
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('seed',type=Path)
args=p.parse_args()

def read(*p):
    return Path(*p).read_bytes()

def ram(*p):
    return read(*p)[0x21000:0x61000]

def word(b, p):
    return struct.unpack_from('<H', b, p)[0]

def row(b,o,kind):
    b=b[o:o+256]
    assert b[:4]==kind
    end=164 if kind==b'DQR1' else 144
    h=2166136261
    for v in b[4:end]:
        h=((h^v)*16777619)&0xffffffff
    assert h==struct.unpack_from('<I',b,end)[0]
    return b

for coins in (299,300):
    allowed=coins==300
    run=f'gargoyle{coins}'
    d=ram(run,'check-3150.state')
    assert struct.unpack_from('<4I',d,0x3e400)==(6,coins,300,1 if allowed else 2)
    assert d[0x36302]&0x20
    end=ram(run,'end.state')
    assert word(d,0x363d4)==word(end,0x363d4)==coins
    assert end[0x389f0]==(0x1f if allowed else 0)
    assert word(end,0x38a20)==(4 if allowed else 0)
    if not allowed:
        assert read(run,'end.sav')[0x1d100:0x1d200]==b'\xff'*256
off=ram('no-eligibility.state')
assert not(off[0x36302]&0x20) and word(off,0x363d4)==300
assert off[0x389f0]==0 and word(off,0x38a20)==0
assert off[0x3e400:0x3e410]==bytes(16)
seed=args.seed.read_bytes()
assert sha256(seed).hexdigest()=='6c77f52432ccac9e7ef20b8919661f98e2a4e2eb2596ef8ac86e6d2da39fcfae'
assert read('no-eligibility.sav')==seed
fresh=read('gargoyle300','end.sav')
r=row(fresh,0x1d100,b'DQR1')
assert word(r,20)==0x8004
for d in (ram('cold','3155.state'),read('sky','linked.ram')):
    assert d[0x389f0]==0x1f and word(d,0x38a20)==4
    assert d[0x3fbc0:0x3fc40]==r[36:164] and word(d,0x363d4)==300
for out in ('cold','sky'):
    assert read(out,'end.sav')==fresh
depart=ram('depart','end.state')
assert depart[0x386ed]==1 and word(depart,0x389d0)==0
returned=read('return','end.sav')
r=row(returned,0x1d200,b'DQT1')
assert read('reopen','end.sav')==returned
for d in (ram('return','end.state'),ram('reopen','3155.state')):
    assert d[0x386ed]==0 and word(d,0x389d0)==55
    assert d[0x389f0]==0x1f and word(d,0x38a20)==4
    assert d[0x3fbc0:0x3fc40]==r[16:144] and word(d,0x363d4)==300
print('Gargoyle: 299 rejected, 300 granted, shared Reborn eligibility flag required; no spend; mGBA and SkyEmu cold exact; 55 XP retained.')
