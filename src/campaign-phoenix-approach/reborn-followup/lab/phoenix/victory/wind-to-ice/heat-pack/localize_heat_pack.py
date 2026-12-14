#!/usr/bin/env python3
"""Align the native Key Items label with the story's Heat Pack award."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, unpack_from
from PIL import Image, ImageDraw, ImageFont

BASE = '3790568d5ed8c6ae8e3c31db24451a2c663ec88e2a38d8dd5ed670159d990653'
ROWS = (0x1794054,0x1b54054,0x1e54054)
LABEL = 0x179118a
FIRST = 0x3900
BANKS = (0x1b00000, 0x1e00000)
OLD = pack('<9H', *range(0x13a5,0x13ad), 0xffff)

def build(src, font_path):
    if sha256(src).hexdigest() != BASE:
        raise ValueError('Expected the exact pinned campaign build.')
    if (any(unpack_from('<3I',src,row) != (0x0979118a,0x0979119c,0) for row in ROWS)
            or src[LABEL:LABEL+len(OLD)] != OLD
            or src.count(pack('<I',0x0979118a)) != len(ROWS)):
        raise ValueError('Unverified key item row or label references.')
    font=ImageFont.truetype(str(font_path),9)
    text='Heat Pack'
    l,t,r,b=font.getbbox(text,anchor='ls')
    width=max(r,round(font.getlength(text)))-min(0,l)+3
    cells=(width+7)//8
    if not 1<=cells<=8 or b-t>8:
        raise ValueError('Text exceeds the original 64-pixel name field.')
    mask=Image.new('L',(cells*8,12))
    ImageDraw.Draw(mask).text((1-min(l,0),9),text,255,font=font,anchor='ls')
    mask=mask.point(lambda x:255 if x>=108 else 0)
    box=mask.getbbox()
    if not box or box[0]<1 or box[2]>=mask.width or box[3]>=12:
        raise ValueError('Text or one-pixel shadow would clip.')
    shadow=Image.new('L',mask.size)
    shadow.paste(mask,(1,1))
    canvas=Image.new('L',mask.size)
    canvas.paste(1,(0,0,*canvas.size),shadow)
    canvas.paste(2,(0,0,*canvas.size),mask)
    data=b''
    for x in range(cells):
        pix=canvas.crop((8*x,0,8*x+8,12)).tobytes()
        data+=bytes(a|(b<<4) for a,b in zip(pix[::2],pix[1::2]))
    out=bytearray(src)
    for bank in BANKS:
        at=bank+FIRST*48
        if src[at:at+len(data)] != b'\xff'*len(data):
            raise ValueError('Glyph reservation is occupied.')
        out[at:at+len(data)]=data
    out[LABEL:LABEL+len(OLD)]=pack('<9H',*range(FIRST,FIRST+cells),*([0xffff]*(9-cells)))
    return bytes(out)

if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('source',type=Path)
    parser.add_argument('output',type=Path)
    parser.add_argument('--font',type=Path,required=True)
    arg=parser.parse_args()
    patched=build(arg.source.read_bytes(),arg.font)
    with arg.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
