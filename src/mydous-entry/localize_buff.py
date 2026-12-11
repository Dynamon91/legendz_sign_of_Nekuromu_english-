#!/usr/bin/env python3
"""Replace the confirmed Kraken magic-defense sprite, preserving sizing/palette."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import unpack_from
from PIL import Image, ImageDraw, ImageFilter, ImageFont

BASE = '877b8601e9c179df9ac23743676e6c693dc0a4f93b56df8a63dc9c761947aa89'
TILES = 0x32cf0a
STOCK = '944ae5a66db5a67f82f1544944c593ea06b6dcce9f0d07c941a7406857ea150c'

def build(src, font_file):
    if sha256(src).hexdigest()!=BASE:
        raise ValueError('Expected the verified Codcolis and Mydous development build.')
    assert unpack_from('<I',src,0xda80)==(0x0832cf08,)
    assert unpack_from('<H',src,TILES-2)==(1024,)
    assert sha256(src[TILES:TILES+1024]).hexdigest()==STOCK
    gfx=Image.new('L',(64,32))
    font=ImageFont.truetype(str(font_file),14)
    for word,y in (('M. Def.',2),('up!',17)):
        x0,y0,x1,y1=font.getbbox(word)
        w,h=x1-x0,y1-y0
        x=(64-w)//2
        assert x>1 and 0<y<h+10 and y+h<31
        mask=Image.new('L',gfx.size)
        ImageDraw.Draw(mask).text((x-x0,y-y0),word,255,font=font)
        mask=mask.point(lambda p:255 if p>=128 else 0)
        gfx.paste(1,(0,0,*gfx.size),mask.filter(ImageFilter.MaxFilter(3)))
        for yy in range(y,y+h):
            q=(yy-y)/max(1,h-1)
            idx=15 if q<0.24 else 12 if q<0.65 else 6
            band=(0,yy,64,yy+1)
            gfx.paste(idx,band,mask.crop(band))
    out=bytearray(src)
    raw=bytearray()
    for y in range(0,32,8):
        for x in range(0,64,8):
            pix=gfx.crop((x,y,x+8,y+8)).tobytes()
            raw.extend(a|b<<4 for a,b in zip(pix[::2],pix[1::2]))
    assert len(raw)==1024
    out[TILES:TILES+1024]=raw
    return bytes(out)

if __name__ == '__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('output',type=Path)
    p.add_argument('--font',default=Path('/usr/share/fonts/truetype/dejavu/DejaVuSans-BoldOblique.ttf'),type=Path)
    a=p.parse_args()
    result=build(a.source.read_bytes(),a.font)
    with a.output.open('xb') as f:f.write(result)
    print(sha256(result).hexdigest())
