#!/usr/bin/env python3
"""Localize battle-only follow-ups, support effects, and missed attacks."""
import argparse
from hashlib import sha256
from pathlib import Path
import struct
BASE='51a8dbdd7181918c794c2ae68ce46fadaa698832f4ef727384f3647818c47c8f'
TARGET='d0ccba6c8b54b23b735921ecb9d2edcf3b3a4cbf74675332c345922c6eb68007'
ROM=0x08000000
D,G,W=0x1e91000,0x1e80000,0x1e95000
TEXT=0x1e96000
LABELS=('Fire','Wind','Water','Earth','Light','Dark')

def build(base):
    if sha256(base).hexdigest()!=BASE:
        raise ValueError('Expected the verified Rockwall checkpoint.')
    dst=bytearray(base)
    def u32(off):return struct.unpack_from('<I',base,off)[0]
    assert [u32(r) for r in (0xfc81d4,0xfc81d8,0xfc81e0)]==[ROM+D,ROM+G,ROM+W]
    def guarded(loc,b,old=None):
        assert dst[loc:loc+len(b)]==(b'\xff'*len(b) if old is None else old),(hex(loc),len(b))
        dst[loc:loc+len(b)]=b
    rows=[]
    orig_jp=(0x13a,0xf9,0xfa,0xc6)
    for i,label in enumerate(LABELS):
        for j in range(2):
            src=0x336b66+i*0x22+j*0x10
            rows.append((src,(0x11f+i,0x19,0x139,*orig_jp)+(0xc6,)*j+(0xffff,),
                         label+' follow-up'+'!'*(j+1)))
    rows.append((0x336c32,(0x5c,0x99,0xc1,0x65,0xf9,0xfa,0xc6,0xffff),'Support effect!'))
    miss=[
        (0xfc9548,0x336c8a,(0x116,0x19,0x130,0x109,0xc,0x4d,0x43,0x2,0xc6,0xffff),'The enemy missed!'),
        (0xfc954c,0x336c9e,(0xffec,0x19,0x130,0x109,0x71,0x5e,0xc6,0xffff),'\uffec missed!'),
        (0xfc95a8,0x336e54,(0xffeb,0x19,0x130,0x109,0x71,0x5e,0xc6,0xffff),'\uffeb missed!'),
    ]
    chars=sorted(set(''.join(label for _,_,label in rows)))
    chars+=sorted(set(''.join(rec[3][1:] if rec[3][0]>=chr(0xff00) else rec[3] for rec in miss))-set(chars))
    codes={c:i for i,c in enumerate(chars,0x305)}
    assert max(codes.values())<=0x32f
    advances={}
    for c,code in codes.items():
        if c==' ': donor=0; advance=5
        else:
            if c.isupper(): donor=0xa4+ord(c)-ord('A')
            elif c.islower(): donor=0x2d5+ord(c)-ord('a')
            else: donor=0x2ef+" !?.,'-&()+:/@".index(c)
            descriptors=struct.unpack_from('<4H',base,D+20*donor+12)
            right=0
            for quadrant,index in enumerate(descriptors):
                at=G+2+32*index
                for p,b in enumerate(base[at:at+32]):
                    if b&15:right=max(right,(p%4)*2+8*(quadrant%2)+1)
                    if b>>4:right=max(right,(p%4)*2+8*(quadrant%2)+2)
            assert 2<=right<=16,(c,donor,right)
            advance=right+1
        guarded(D+20*code,base[D+20*donor:D+20*(donor+1)])
        advances[c]=advance
        guarded(W+code,bytes([advance]),base[W+code:W+code+1])
    cur=TEXT
    for index,(src,native,english) in enumerate(rows):
        expected=struct.pack('<'+'H'*len(native),*native)
        assert base[src:src+len(expected)]==expected
        blob=struct.pack('<'+'H'*(1+len(english)),*[codes[c] for c in english],0xffff)
        assert all(codes[c]<0xff00 for c in english) and sum(advances[c] for c in english)<=190
        guarded(cur,blob)
        ref=0xfc9500+index*4
        guarded(ref,struct.pack('<I',ROM+cur),struct.pack('<I',ROM+src))
        cur+=len(blob)
    assert cur==0x1e961b8
    for ref,src,native,english in miss:
        expected=struct.pack('<'+'H'*len(native),*native)
        assert base[src:src+len(expected)]==expected
        values=[ord(c) if c>=chr(0xff00) else codes[c] for c in english]+[0xffff]
        assert [v for v in values if v>=0xff00]==[v for v in native if v>=0xff00]
        blob=struct.pack('<'+'H'*len(values),*values)
        guarded(cur,blob);guarded(ref,struct.pack('<I',ROM+cur),struct.pack('<I',ROM+src))
        cur+=len(blob)
    assert sha256(dst).hexdigest()==TARGET
    return dst

if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('source',type=Path);a.add_argument('output',type=Path);p=a.parse_args()
    d=build(p.source.read_bytes())
    with p.output.open('xb') as f:f.write(d)
    print(sha256(d).hexdigest())
