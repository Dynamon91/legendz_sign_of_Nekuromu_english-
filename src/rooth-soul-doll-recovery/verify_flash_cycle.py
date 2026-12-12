#!/usr/bin/env python3
"""Verify local native mGBA captures, without writing or copying battery data."""
from argparse import ArgumentParser
from pathlib import Path
from struct import unpack_from
import hashlib

p=ArgumentParser(description=__doc__)
p.add_argument('woods_save',type=Path)
p.add_argument('--root',type=Path,default=Path('.'))
a=p.parse_args()
r=a.root
woods=a.woods_save.read_bytes()
assert len(woods)==65536

def get(f): return (r/f).read_bytes()
def sha(b): return hashlib.sha256(b).hexdigest()
def require_file(f,s):
    b=get(f)
    assert sha(b)==s,(f,sha(b))
    return b

assert get('stock.sav')==woods
expanded=woods+b'\xff'*65536
assert get('probe.sav')==expanded
assert get('normal64/observed.sav')==expanded
assert get('continued128/observed.sav')==get('sentinel-test-only.sav')
assert get('normal64/reopened.png')==get('continued128/reopened.png')
for x in ('own128','owncombined'):
    assert get(f'{x}/observed.sav')==expanded
    assert get(f'{x}/room.png')==get('own64/room.png')
    for f in (12,16):
        assert get(f'{x}/step{f}.state')[0x60bc0:0x60c40]==b'\xff'*128
fresh,depart,returned=(get(x+'/end.sav') for x in ('fresh','first','returned'))
assert all(len(x)==131072 for x in (fresh,depart,returned))
assert fresh[0x1d000:0x1d004]==b'DQR1'
link=fresh[0x1d024:0x1d0a4]
assert link==get('fresh/27850.state')[0x60bc0:0x60c40]
assert link==get('first/2380.state')[0x60bc0:0x60c40]
assert depart[0x1b000:0x1b004]==b'DQM\x02'
assert returned[0x1d100:0x1d104]==b'DQT1'
assert get('again/observed.sav')==returned
assert get('disk-128/legendz.sav')==returned
assert get('disk-64/legendz.sav')==expanded
assert [unpack_from('<I',get(f),0x599d0)[0] for f in
        ('first/end.state','returned/end.state','again/field.state')]==[21,76,76]
assert [get(f)[0x596ed] for f in
        ('first/end.state','returned/end.state','again/field.state')]==[1,0,0]
print('PASS: unchanged original, guarded legacy refusal, authentic Reborn, cold departure, one reward, two independent reopen paths.')
