"""Repaint the native three-line Pod Training Bonus sprite."""
import argparse,hashlib
from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter,ImageFont

BASE_HASH='ae5ddc2e0c191d44a3c251bd611c54b155f4e11b39c00952b1fd0909d9a81f1d'
ASSET=0x628f94
# 45 indexed tiles are DMA'd into a multipart, 88×40 overlay. Tile 4 is
# the single shared blank, so any screen coordinate mapped to it stays
# blank, even when the sprite slides into the viewport or flashes.
MAP=(
    (0,1,2,3,4,4,4,4,4,4,4),
    (5,6,7,8,4,9,10,11,12,13,14),
    (15,16,17,18,19,20,21,22,23,24,25),
    (26,27,28,29,30,31,32,33,34,35,4),
    (4,36,37,38,39,40,41,42,43,44,4),
)

def place(pix,text,fontpath,size,top,limit_w,limit_h,colors,x=None):
    f=ImageFont.truetype(str(fontpath),size)
    l,t,r,b=f.getbbox(text)
    shape=Image.new('L',(r-l,b-t))
    ImageDraw.Draw(shape).text((-l,-t),text,255,font=f)
    if shape.width>limit_w or shape.height>limit_h:
        shape=shape.resize((min(shape.width,limit_w),min(shape.height,limit_h)),Image.Resampling.LANCZOS)
    shape=shape.point(lambda p:255 if p>=108 else 0)
    assert shape.getbbox(),text
    if x is None:
        x=(pix.width-shape.width)//2
    mask=Image.new('L',pix.size)
    mask.paste(shape,(x,top))
    pix.paste(1,(0,0,*pix.size),mask.filter(ImageFilter.MaxFilter(3)))
    for y in range(shape.height):
        level=min(len(colors)-1,y*len(colors)//shape.height)
        pix.paste(colors[level],(0,top+y,pix.width,top+y+1),mask.crop((0,top+y,pix.width,top+y+1)))

def data(fontpath):
    pix=Image.new('L',(88,40))
    place(pix,'Pod',fontpath,12,2,26,10,(6,5,4),2)
    place(pix,'Training',fontpath,16,17,74,11,(15,14,13,12))
    place(pix,'Bonus!',fontpath,14,30,68,9,(15,14,13,12))
    tiles={}
    for y,row in enumerate(MAP):
        for x,t in enumerate(row):
            a=pix.crop((x*8,y*8,x*8+8,y*8+8)).tobytes()
            b=bytes(lo|hi<<4 for lo,hi in zip(a[::2],a[1::2]))
            if t==4:
                assert not any(b),(x,y,'text entered a shared blank tile')
            assert t not in tiles or tiles[t]==b
            tiles[t]=b
    return b''.join(tiles[i] for i in range(45))

def patch(src,fontpath):
    assert hashlib.sha256(src).hexdigest()==BASE_HASH
    out=bytearray(src)
    art=data(fontpath)
    assert len(art)==0x5a0
    assert src[ASSET+4*32:ASSET+5*32]==bytes(32)
    assert src[ASSET-2:ASSET]==bytes.fromhex('a005')
    assert src[ASSET+len(art):ASSET+len(art)+4]==bytes.fromhex('18002800')
    out[ASSET:ASSET+len(art)]=art
    return out

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--font',required=True,type=Path)
    opt=p.parse_args()
    patched=patch(opt.source.read_bytes(),opt.font)
    with opt.output.open('xb') as f:f.write(patched)
