"""Verify actual Reborn selection and native payloads from emulator captures."""
from pathlib import Path
import struct

START = 0x1d100
SAVE = 0x20000
LINK = 0x3fbc0
WALLET = 0x363d4
ACTOR = 0x389f0
CLASS = 0x38a20

def read(*p):
    return Path(*p).read_bytes()

def ram(*p):
    return read(*p)[0x21000:0x61000]

def word(b, p):
    return struct.unpack_from('<H', b, p)[0]

def row(b,offset=START):
    b=b[offset:offset+256]
    assert b[:4]==b'DQR1'
    h=2166136261
    for v in b[4:164]:
        h=((h^v)*16777619)&0xffffffff
    assert h==struct.unpack_from('<I',b,164)[0]
    return b, b[36:164]

def cold(case):
    b=read(case+'.sav')
    assert read('cold-'+case,'end.sav')==b
    return ram('cold-'+case,'3155.state')

def restored(mem,expected):
    assert mem[LINK:LINK+128]==expected

for n,cut,act,idx,xp,wrong,wrong_cut in (('harpy',150,0x56,4,50,'mermaid',200),('mermaid',200,0x18,5,55,'harpy',150)):
    for family in ('', 'new'):
        pfx=n if not family else family+n.title()
        for passes in (False, True):
            coins=cut-(not passes)
            case=pfx+str(coins)
            d=ram(case,'check-3150.state')
            end=ram(case,'end.state')
            assert struct.unpack_from('<4I',d,0x3e400)==(idx,coins,cut,1 if passes else 2)
            assert word(d,WALLET)==word(end,WALLET)==coins
            assert end[ACTOR]==(act if passes else 0)
            b=read(case,'end.sav')
            assert len(b)==SAVE
            if passes:
                r,_=row(b)
                assert word(r,20)==(0x8200|act if family else 0x8002)
            else:
                assert b[START:START+256]==b'\xff'*256
    other,payload_wrong=row(read(wrong+str(wrong_cut),'end.sav'))
    r,payload=row(read('new'+n.title()+str(cut),'end.sav'))
    d=cold('old-'+n+'-cross')
    assert d[ACTOR]==act and d[CLASS]==2
    restored(d,payload_wrong)
    d=cold('new-'+n+'-mixed')
    assert d[ACTOR]==act and d[CLASS]==2
    restored(d,payload)
    s=read('sky-'+n,'linked.ram')
    assert s[ACTOR]==act and s[CLASS]==2
    restored(s,payload)
    assert read('sky-'+n,'end.sav')==read('new-'+n+'-mixed.sav')
    for why in ('wrong','legacy'):
        d=cold(f'new-{n}-{why}-only')
        restored(d,b'\xff'*128)
    start=ram('depart-'+n,'end.state')
    assert start[0x386ed]==1 and word(start,0x389d0)==0
    returned=read('return-'+n,'end.sav')
    q=returned[0x1d200:0x1d300]
    assert q[:4]==b'DQT1'
    assert read('reopen-'+n,'end.sav')==returned
    for d in (ram('return-'+n,'end.state'),ram('reopen-'+n,'3155.state')):
        assert d[0x386ed]==0 and word(d,0x389d0)==xp and word(d,WALLET)==cut
        assert d[ACTOR]==act and d[CLASS]==2
        restored(d,q[16:144])
    print(f'{n}: {cut-1} denied, {cut} grants without spending; restored exact Doll in both cores; {xp} XP preserved across cold restart.')
