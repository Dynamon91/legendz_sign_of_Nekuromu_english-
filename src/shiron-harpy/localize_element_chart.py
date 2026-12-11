#!/usr/bin/env python3
"""Localize the six labels on the native battle element chart."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter,ImageFont

BASE='08eb9a17143969b312d585e79984d3787ea4ca8ed0ed0a15ae073b34f120d42e'
STOCK='9f009845da4c2ba35c473fdb5a4d1f3604adabe77465c007ea32a8a18705a379'
PARTS=((0,0,64,64,0x127544),(0,64,32,16,0x127d44),(32,64,32,16,0x127e44),
       (64,64,32,16,0x127f44),(64,0,64,64,0x128044),(96,64,16,16,0x128844),
       (112,72,8,8,0x1288c4))
RECTS=(
    ((33,6,43,17),37,8,'Fire'), ((58,6,77,17),66,8,'Earth'), ((98,6,123,17),109,8,'Light'),
    ((3,63,19,76),17,65,'Water'), ((34,63,51,76),49,65,'Wind'), ((73,64,91,76),87,65,'Dark'),
)

def locations():
    for x,y,w,h,off in PARTS:
        for yy in range(y,y+h,8):
            for xx in range(x,x+w,8):
                yield xx,yy,off
                off+=32

def build(src,font_file):
    if sha256(src).hexdigest()!=BASE:
        raise ValueError('Expected the verified Twin Peaks development ROM.')
    if sha256(src[0x127544:0x1288e4]).hexdigest()!=STOCK:
        raise ValueError('Unexpected chart art.')
    canvas=Image.new('L',(128,80))
    for x,y,off in locations():
        for i,b in enumerate(src[off:off+32]):
            canvas.putpixel((x+(2*i)%8,y+i//4),b&15)
            canvas.putpixel((x+(2*i)%8+1,y+i//4),b>>4)
    native=canvas.copy()
    # Fill just the ink pixels with the adjacent background index, retaining
    # the gold rules and chart geometry behind the former captions.
    masks={(x,y) for (a,b,c,d),_,_,_ in RECTS for y in range(b,d)
           for x in range(a,c) if native.getpixel((x,y)) in (4,15)}
    for x,y in masks:
        near=min((q for q in range(max(0,x-30),min(128,x+31))
                  if (q,y) not in masks and native.getpixel((q,y)) not in (4,15,0)),
                 key=lambda q:(abs(x-q),q))
        canvas.putpixel((x,y),native.getpixel((near,y)))
    font=ImageFont.truetype(str(font_file),8)
    for _,center,y,label in RECTS:
        l,t,r,b=font.getbbox(label)
        w,h=r-l,b-t
        assert w<=27 and h<=9
        mask=Image.new('L',canvas.size)
        ImageDraw.Draw(mask).text((center-w//2-l,y-t),label,255,font=font)
        mask=mask.point(lambda p:255 if p>=115 else 0)
        canvas.paste(4,(0,0,*canvas.size),mask.filter(ImageFilter.MaxFilter(3)))
        canvas.paste(15,(0,0,*canvas.size),mask)
    out=bytearray(src)
    for x,y,off in locations():
        px=canvas.crop((x,y,x+8,y+8)).tobytes()
        out[off:off+32]=bytes(a|(b<<4) for a,b in zip(px[::2],px[1::2]))
    return bytes(out)

if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('output',type=Path)
    p.add_argument('--font',default=Path('/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf'),type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes(),a.font)
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
