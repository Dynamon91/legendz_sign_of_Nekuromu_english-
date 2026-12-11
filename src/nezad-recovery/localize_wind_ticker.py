#!/usr/bin/env python3
"""Localize both native Wind follow-up tickers without changing battle behavior."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from
from PIL import Image, ImageDraw, ImageFont

BASE="68039c05c993827a492fe9f49b7fd96fe70d7a348de1d059b7c85cc8a939e4d2"
ROM=0x08000000
REFS=(0xfc9508,0xfc950c)
ROWS=(0x336b88,0x336b98)
STOCK=(0x120,0x19,0x139,0x13a,0xf9,0xfa,0xc6)

def build(src, font_path):
    if sha256(src).hexdigest()!=BASE:
        raise ValueError("Expected the verified Nezad recovery build.")
    out=bytearray(src)
    if unpack_from("<2I",src,0xfc81d4)!=(0x09731000,0x09720000) or unpack_from("<I",src,0xfc81e0)!=(0x082cff42,):
        raise ValueError("Unexpected battle font tables.")
    desc,gfx,widths=0x1731000,0x1720000,0x2cff42
    f=ImageFont.truetype(str(font_path),12)
    d=src[desc+0x1a9*20:desc+0x1a9*20+12]
    tile=0x860
    code=0x329
    if src[gfx+2:gfx+34]!=bytes(32):
        raise ValueError("Unexpected transparent battle tile.")
    tile_ids={bytes(32):0}
    def blank(where,data):
        if src[where:where+len(data)]!=b'\xff'*len(data):
            raise ValueError(f"Reservation at {where:#x} is occupied.")
        out[where:where+len(data)]=data
    for i,(ref,row) in enumerate(zip(REFS,ROWS)):
        native=STOCK+(0xc6,)*i+(0xffff,)
        if unpack_from("<I",src,ref)!=(ROM+row,) or unpack_from(f"<{len(native)}H",src,row)!=native:
            raise ValueError("Unexpected Wind follow-up script.")
        caption="Wind follow-up"+"!"*(i+1)
        l,t,r,b=f.getbbox(caption)
        if r-l>112 or b-t>12:
            raise ValueError("Ticker art exceeds the native text band.")
        cols=(r-l+15)//16
        bitmap=Image.new("L",(cols*16,16))
        ImageDraw.Draw(bitmap).text((-l,3-t),caption,255,font=f)
        bitmap=bitmap.point(lambda p:15 if p>=108 else 0)
        first=code
        for cell in range(cols):
            indices=[]
            for y in (0,8):
                for x in (16*cell,16*cell+8):
                    raw=bitmap.crop((x,y,x+8,y+8)).tobytes()
                    packed=bytes(a|(b<<4) for a,b in zip(raw[::2],raw[1::2]))
                    if packed not in tile_ids:
                        at=gfx+2+tile*32
                        if at+32>desc:
                            raise ValueError("Battle tile bank overflow.")
                        blank(at,packed)
                        tile_ids[packed]=tile
                        tile+=1
                    indices.append(tile_ids[packed])
            blank(desc+code*20,d+pack("<4H",*indices))
            out[widths+code]=16
            code+=1
        if cols>=len(native):
            raise ValueError("Caption needs more slots than the original.")
        pack_into(f"<{cols+1}H",out,row,*range(first,code),0xffff)
    return bytes(out)

if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path);p.add_argument("output",type=Path)
    p.add_argument("--font",type=Path,default=Path("/usr/share/fonts/truetype/liberation2/LiberationSans-BoldItalic.ttf"))
    a=p.parse_args()
    patched=build(a.source.read_bytes(),a.font)
    with a.output.open("xb") as f:f.write(patched)
    print(sha256(patched).hexdigest())
