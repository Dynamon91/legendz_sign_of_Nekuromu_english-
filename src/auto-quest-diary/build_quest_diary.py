"""Install an outlined English Quest Diary caption in the native report scene."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from
from PIL import Image, ImageDraw, ImageFilter, ImageFont

BASE_HASH='5c31ec0bf94b0dc2f42e074a3d599ec7f682edbbb08c475c9f619170b33efcc9'
REF,CAPTION=0x0f4074,0xa0dc28
NATIVE=(0x0019,0x013d,0x013e,0x013f,0x0140)
GFX,DESC=0x1720000,0x1731000
FIRST=0x267
COUNT=5

def art(font_path):
    font=ImageFont.truetype(str(font_path),12)
    text='Quest Diary'
    l,t,r,b=font.getbbox(text)
    mask=Image.new('L',(r-l,b-t))
    ImageDraw.Draw(mask).text((-l,-t),text,font=font,fill=255)
    if mask.width>73 or mask.height>12:mask=mask.resize((min(73,mask.width),min(12,mask.height)),Image.Resampling.LANCZOS)
    mask=mask.point(lambda p:255 if p>=108 else 0)
    ink=Image.new('L',(80,16))
    assert mask.height<=12
    ink.paste(mask,(1,2))
    tile=Image.new('L',ink.size)
    tile.paste(2,(0,0,80,16),ink.filter(ImageFilter.MaxFilter(3)))
    tile.paste(15,(0,0,80,16),ink)
    for x in range(0,80,16):
        out=bytearray()
        for y in (0,8):
            for h in (0,8):
                p=tile.crop((x+h,y,x+h+8,y+8)).tobytes()
                out.extend(a|(b<<4) for a,b in zip(p[::2],p[1::2]))
        yield bytes(out)

def patch(src,font):
    assert sha256(src).hexdigest()==BASE_HASH
    assert unpack_from('<I',src,REF)[0]==0x08000000+CAPTION
    assert unpack_from('<5H',src,CAPTION)==NATIVE
    assert src[CAPTION+10:CAPTION+18]==bytes.fromhex('0001020304ffffff')
    out=bytearray(src)
    count=unpack_from('<H',src,GFX)[0]
    assert count==0xfd60
    blank=src[DESC:DESC+20]
    assert blank[12:]==bytes(8)
    tiles=bytearray()
    for i,raw in enumerate(art(font)):
        at=DESC+(FIRST+i)*20
        assert src[at:at+20]==blank
        # Reserve complete 16px cells. The renderer uses the same native
        # fade, palette, timing and layer priority as for the stock caption.
        q=(count+len(tiles))//32
        pack_into('<4H',out,at+12,q,q+1,q+2,q+3)
        tiles.extend(raw)
    at=GFX+2+count
    assert count+len(tiles)<=0xffe0
    assert src[at:at+len(tiles)]==b'\xff'*len(tiles)
    out[at:at+len(tiles)]=tiles
    pack_into('<H',out,GFX,count+len(tiles))
    pack_into('<5H',out,CAPTION,*range(FIRST,FIRST+COUNT))
    return out

if __name__=='__main__':
    a=ArgumentParser(description=__doc__)
    a.add_argument('source',type=Path); a.add_argument('output',type=Path)
    a.add_argument('--font',required=True,type=Path)
    p=a.parse_args()
    patched=patch(p.source.read_bytes(),p.font)
    with p.output.open('xb') as f:f.write(patched)
