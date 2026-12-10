#!/usr/bin/env python3
"""Localize five battle stat-gain labels while preserving stock ticker timing."""
import argparse
import struct
from hashlib import sha256
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
BASE='34dcc56aa2ef159092de13b35a51c9917337a03c882282cab29e198150598607'
TARGET='fe5d149b53ada08b6e8d429be44f1edc446e7c650b533011edea59192649243a'
ROM=0x08000000
D,G,W=0x1e91000,0x1e80000,0x1e95000
ND=0x1e9a000
ROWS=((0x337508,(0x11,6,0x27),'Attack'),(0x33751a,(0x126,0x127,0x125),'Defense'),(0x33752c,(0x10d,0x125),'Magic'),(0x33753c,(0x10d,0x126,0x127),'M. Def.'),(0x33754e,(0xd,0x3e,0x24,0xb),'Speed'))
TAIL=(0,0xffe9,0xb8,0xb3,0xc6,0xffff)
def build(base,font_path='/usr/share/fonts/truetype/dejavu/DejaVuSans-BoldOblique.ttf'):
    if sha256(base).hexdigest()!=BASE:
        raise ValueError('Expected the verified Agadia entrance ROM.')
    dst=bytearray(base)
    def p(n):return struct.pack('<I',ROM+n)
    def words(v):return struct.pack('<'+'H'*len(v),*v)
    def replace(at,old,new):
        assert len(old)==len(new) and dst[at:at+len(old)]==old,(hex(at),len(old))
        dst[at:at+len(new)]=new
    def blank(at,b):replace(at,b'\xff'*len(b),b)
    assert [base[r:r+4] for r in (0xfc81d4,0xfc81d8,0xfc81e0)]==[p(D),p(G),p(W)]
    assert base[0xfc973c:0xfc9744]==p(0x3374e4)+p(0x3374f4)
    font=ImageFont.truetype(str(font_path),12)
    alias=0x333
    desc=bytearray(base[D:D+alias*20])
    template=base[D:D+12]
    assert template.hex()=='080008000000004000000000'
    assert base[G+2:G+34]==bytes(32)
    nxt=0x83b
    cache={bytes(32):0}
    for i,(off,native,label) in enumerate(ROWS):
        assert base[0xfc9744+4*i:0xfc9748+4*i]==p(off)
        expected=words(native+TAIL)
        assert base[off:off+len(expected)]==expected
        widths=[base[W+v] for v in native]
        total=sum(widths)
        assert all(1<=n<=16 for n in widths)
        l,t,r,b=font.getbbox(label,anchor='ls')
        mask=Image.new('L',(r-l,16))
        ImageDraw.Draw(mask).text((-l,12),label,255,font=font,anchor='ls')
        box=mask.getbbox();assert box and box[1]>=2 and box[3]<=16
        mask=mask.crop((box[0],0,box[2],16))
        if mask.width>total:mask=mask.resize((total,16),Image.Resampling.LANCZOS)
        art=Image.new('L',(total,16));art.paste(mask.point(lambda g:15 if g>=100 else 0),(total-mask.width,0))
        codes=[];x=0
        for width in widths:
            chunk=Image.new('L',(16,16));chunk.paste(art.crop((x,0,x+width,16)),(0,0));x+=width
            ids=[]
            for sy in (0,8):
                for sx in (0,8):
                    px=chunk.crop((sx,sy,sx+8,sy+8)).tobytes()
                    tile=bytes(a|(b<<4) for a,b in zip(px[::2],px[1::2]))
                    if tile not in cache:
                        assert G+2+32*(nxt+1)<=D
                        blank(G+2+32*nxt,tile); cache[tile]=nxt;nxt+=1
                    ids.append(cache[tile])
            assert len(desc)==20*alias
            desc.extend(template+words(ids))
            replace(W+alias,base[W+alias:W+alias+1],bytes([width]))
            codes.append(alias);alias+=1
        assert [dst[W+v] for v in codes]==widths
        replace(off,words(native),words(codes))
        assert dst[off+2*len(native):off+len(expected)]==words(TAIL)
    blank(ND,desc);replace(0xfc81d4,p(D),p(ND))
    assert dst[D:D+0x333*20]==base[D:D+0x333*20]
    assert sha256(dst).hexdigest()==TARGET
    return dst

if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('source',type=Path);a.add_argument('output',type=Path)
    p=a.parse_args()
    d=build(p.source.read_bytes())
    with p.output.open('xb') as f:f.write(d)
    print(sha256(d).hexdigest())
