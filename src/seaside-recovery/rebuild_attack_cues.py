#!/usr/bin/env python3
"""Translate the observed player/enemy attack ticker, preserving its name tokens."""
from pathlib import Path
from hashlib import sha256
from struct import pack,pack_into,unpack_from
import argparse
from PIL import Image,ImageDraw,ImageFont

BASES={
"e015bce0bc1a9d549debd9a859e774a4b0cb0601e9e4118006109b838baeb4bb",
}
ROM=0x08000000
GFX=0x1720000
DESC=0x1731000
TEXT=0x1736800
FIRST=0x300
ROWS=((0xfc94c4,0x336a32,0xffec),(0xfc9534,0x336c42,0xffeb))

def words(*v):return pack("<"+"H"*len(v),*v)

def build(src,font_file):
    if sha256(src).hexdigest() not in BASES:
        raise ValueError("Expected the pinned roster or Gold Pit lab ROM.")
    d=bytearray(src)
    if unpack_from("<2I",src,0xfc81d4)!=(ROM+DESC,ROM+GFX):
        raise ValueError("Unexpected battle glyph pointers.")
    font=ImageFont.truetype(str(font_file),13)
    text=" attacks!"
    box=font.getbbox(text)
    shape=Image.new("L",(box[2]-box[0],box[3]-box[1]))
    ImageDraw.Draw(shape).text((-box[0],-box[1]),text,255,font=font)
    shape=shape.point(lambda p:255 if p>=100 else 0)
    width=(shape.width+15)//16*16
    assert width<=80 and shape.height<=13
    canvas=Image.new("L",(width,16))
    canvas.paste(15,(0,3,shape.width,3+shape.height),shape)
    tiles=bytearray()
    design=src[DESC+0x1a9*20:DESC+0x1a9*20+12]
    end=unpack_from("<H",src,GFX)[0]
    assert end==0xffe0
    end+=512  # Four fitted No move glyphs occupy the first 512 appended bytes.
    start=GFX+2+end
    for i,x in enumerate(range(0,width,16)):
        ids=[]
        for y in (0,8):
            for dx in (0,8):
                raw=canvas.crop((x+dx,y,x+dx+8,y+8)).tobytes()
                ids.append((end+len(tiles))//32)
                tiles.extend(a|b<<4 for a,b in zip(raw[::2],raw[1::2]))
        off=DESC+20*(FIRST+i)
        assert d[off:off+20]==b"\xff"*20
        d[off:off+20]=design+words(*ids)
    assert d[start:start+len(tiles)]==b"\xff"*len(tiles) and start+len(tiles)<DESC
    d[start:start+len(tiles)]=tiles
    # The renderer addresses individual glyph tiles. Keep the 16-bit stock
    # length intact; the appended graphics are indexed just like diary tails.
    cursor=TEXT
    for ref,orig,name in ROWS:
        assert unpack_from("<I",src,ref)[0]==ROM+orig
        assert src[orig:orig+12]==words(name,0x19,0x130,0x109,0xc6,0xffff)
        line=words(name,*range(FIRST,FIRST+width//16),0xffff)
        assert d[cursor:cursor+len(line)]==b"\xff"*len(line)
        d[cursor:cursor+len(line)]=line
        pack_into("<I",d,ref,ROM+cursor)
        cursor+=len(line)
    return d

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path);p.add_argument("output",type=Path)
    p.add_argument("--font",required=True,type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes(),a.font)
    with a.output.open("xb") as f:f.write(patched)
    print(sha256(patched).hexdigest())
