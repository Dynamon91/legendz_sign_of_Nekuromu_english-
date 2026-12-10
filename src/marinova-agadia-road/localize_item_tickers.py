#!/usr/bin/env python3
"""Localize battle item-use, cure and recovery captions without altering effects."""
import argparse
import struct
from hashlib import sha256
from pathlib import Path
BASE='eb2e11e2c31a7138d40ebed7b30d2bd90be6ed90c7d7ace731620614b73f95a8'
TARGET='11720ca8528ff2ed11776375640d794f92e0bdaea383cb013eb96dcfe46b40f9'
D,G,W=0x1e91000,0x1e80000,0x1e95000
ROM,TEXT=0x08000000,0x1e96300
PREV_CHARS=' !-DEFLSWacdefghiklnoprtuwTmsy'
GLYPHS=" !?.,'-&()+:/@"
ROWS=(
 (0xfc94c8,0x336a3e,'eeff1a00330134012d0035014d001000c600ffff','\uffee used an item!'),
 (0xfc94cc,0x336a52,'16011a00efff2d0035014d001000c600ffff','Enemy used \uffef!'),
 (0xfc95e0,0x336f4e,'f300f400c600ffff','HP up!'),
 (0xfc95e4,0x336f56,'b000b3000000e9fff300f400c600ffff','MP +\uffe9!'),
 (0xfc95e8,0x336f66,'5d006d006500a8000000e9fff300f400c600ffff','Shift E +\uffe9!'),
 (0xfc963c,0x337110,'ecff19001001110112011301f300f400c600ffff','\uffec is cured!'),
 (0xfc9640,0x337124,'ecff1a001401150106002700f300f400c600ffff','\uffec revived!'),
)
def build(base):
    if sha256(base).hexdigest()!=BASE:
        raise ValueError('Expected the verified Lighthouse checkpoint ROM.')
    dst=bytearray(base)
    def p(n):return struct.pack('<I',ROM+n)
    def replace(at,old,new):
        assert len(old)==len(new) and dst[at:at+len(old)]==old,(hex(at),len(old))
        dst[at:at+len(new)]=new
    assert [base[r:r+4] for r in (0xfc81d4,0xfc81d8,0xfc81e0)]==[p(D),p(G),p(W)]
    def art(c):
        if c==' ': return 0,5
        if c.isupper(): donor=0xa4+ord(c)-65
        elif c.islower(): donor=0x2d5+ord(c)-97
        else: donor=0x2ef+GLYPHS.index(c)
        right=0
        for quadrant,index in enumerate(struct.unpack_from('<4H',base,D+20*donor+12)):
            at=G+2+32*index
            for i,b in enumerate(base[at:at+32]):
                x=(i%4)*2+8*(quadrant%2)
                if b&15:right=max(right,x+1)
                if b>>4:right=max(right,x+2)
        assert 2<=right<=16,(c,donor,right)
        return donor,right+1
    def desc(code): return base[D+20*code:D+20*(code+1)]
    codes={c:i for i,c in enumerate(PREV_CHARS,0x305)}
    assert max(codes.values())==0x322 and len(codes)==30
    for c,code in codes.items():
        donor,advance=art(c)
        assert desc(code)==desc(donor) and base[W+code]==advance,hex(code)
    new=sorted({c for *_,label in ROWS for c in label if ord(c)<0xff00}-set(codes))
    for code,c in enumerate(new,0x323):
        donor,advance=art(c); codes[c]=code
        replace(D+20*code,b'\xff'*20,desc(donor))
        replace(W+code,base[W+code:W+code+1],bytes([advance]))
    assert max(codes.values())<0x340
    # Match the stock three-packet, 42px advance. Longer captions overlapped
    # the separate dynamic healing amount in the native animation.
    from PIL import Image,ImageDraw,ImageFont
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-BoldOblique.ttf',11)
    l,t,r,b=font.getbbox('HP up!')
    assert r-l<=42 and b-t<=12
    mask=Image.new('L',(42,16))
    ImageDraw.Draw(mask).text((-l,3-t),'HP up!',255,font=font)
    art=mask.point(lambda n:15 if n>=100 else 0)
    next_tile=0x830
    cache={bytes(32):0}
    hp_codes=[]
    for code,left,advance in ((0x328,0,16),(0x329,16,16),(0x32a,32,10)):
        ids=[]
        im=Image.new('L',(16,16))
        im.paste(art.crop((left,0,left+advance,16)),(0,0))
        for sy in (0,8):
            for sx in (0,8):
                vals=im.crop((sx,sy,sx+8,sy+8)).tobytes()
                block=bytes(a|(b<<4) for a,b in zip(vals[::2],vals[1::2]))
                if block not in cache:
                    replace(G+2+32*next_tile,b'\xff'*32,block)
                    cache[block]=next_tile
                    next_tile+=1
                ids.append(cache[block])
        replace(D+20*code,b'\xff'*20,desc(0)[:12]+struct.pack('<4H',*ids))
        replace(W+code,base[W+code:W+code+1],bytes([advance]))
        hp_codes.append(code)
    at=TEXT
    for ref,src,expected,label in ROWS:
        native=bytes.fromhex(expected); assert base[src:src+len(native)]==native,(hex(src),base[src:src+len(native)].hex())
        values=[ord(c) if ord(c)>=0xff00 else codes[c] for c in label]+[0xffff]
        if ref==0xfc95e0: values=hp_codes+[0xffff]
        assert [v for v in values if v>=0xff00]==[v for v in struct.unpack('<'+'H'*(len(native)//2),native) if v>=0xff00]
        assert sum(dst[W+codes[c]] for c in label if ord(c)<0xff00)<145
        blob=struct.pack('<'+'H'*len(values),*values)
        replace(at,b'\xff'*len(blob),blob)
        replace(ref,p(src),p(at))
        at+=len(blob)
    assert at==0x1e96398 and sha256(dst).hexdigest()==TARGET
    return dst

if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('source',type=Path);a.add_argument('output',type=Path);p=a.parse_args()
    d=build(p.source.read_bytes())
    with p.output.open('xb') as f:f.write(d)
    print(sha256(d).hexdigest())
