#!/usr/bin/env python3
"""Localize the Power Stone Attack up! ticker at its native width."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from
from PIL import Image, ImageDraw, ImageFont

BASE='3b5259da409cb04bf2e18ccd04b3ffd402e716a9b543da9d5cd97b374b58019e'
ROM=0x08000000
D,G,W=0x1731000,0x1720000,0x2cff42
REF,OLD,ROW=0xfc96d0,0x33736e,0x1fbbd50
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-BoldOblique.ttf'


def build(source, font_path):
    if sha256(source).hexdigest()!=BASE:
        raise ValueError('Expected the verified Power Stone art development ROM.')
    if tuple(unpack_from('<I',source,p)[0]-ROM for p in (0xfc81d4,0xfc81d8,0xfc81e0))!=(D,G,W):
        raise ValueError('Unexpected battle font tables.')
    if unpack_from('<I',source,REF)!=(ROM+OLD,) or unpack_from('<7H',source,OLD)!=(0x11,6,0x27,0xb8,0xb3,0xc6,0xffff):
        raise ValueError('Unexpected native Attack up ticker.')
    advances=(15,16,12,12,12,10)
    if tuple(source[W+j] for j in (0x11,6,0x27,0xb8,0xb3,0xc6))!=advances:
        raise ValueError('Unexpected Attack up ticker width.')
    output=bytearray(source)

    def allocate(at,data):
        if source[at:at+len(data)]!=b'\xff'*len(data):
            raise ValueError(f'Occupied reservation: {at:#x}')
        output[at:at+len(data)]=data

    font=ImageFont.truetype(font_path,11)
    label='Attack up!'
    left,top,right,bottom=font.getbbox(label)
    if right-left>sum(advances) or bottom-top>12:
        raise ValueError('Attack up art exceeds its native box.')
    mask=Image.new('L',(sum(advances),16))
    ImageDraw.Draw(mask).text(((sum(advances)-(right-left))//2-left,3-top),label,255,font=font)
    art=mask.point(lambda n:15 if n>=100 else 0)
    alias_start,next_tile=0x33a,0x830
    template=source[D:D+12]
    if template.hex()!='080008000000004000000000' or source[G+2:G+34]!=bytes(32):
        raise ValueError('Unexpected standard glyph/template.')
    cache={bytes(32):0}
    left=0
    for alias,width in enumerate(advances,alias_start):
        glyph=Image.new('L',(16,16))
        glyph.paste(art.crop((left,0,left+width,16)),(0,0))
        left+=width
        ids=[]
        for y in (0,8):
            for x in (0,8):
                pixels=glyph.crop((x,y,x+8,y+8)).tobytes()
                tile=bytes(a|(b<<4) for a,b in zip(pixels[::2],pixels[1::2]))
                if tile not in cache:
                    if G+2+32*(next_tile+1)>D:
                        raise ValueError('Tile allocation would overlap the glyph table.')
                    allocate(G+2+next_tile*32,tile)
                    cache[tile]=next_tile
                    next_tile+=1
                ids.append(cache[tile])
        allocate(D+20*alias,template+pack('<4H',*ids))
        output[W+alias]=width
    allocate(ROW,pack('<7H',*range(alias_start,alias_start+6),0xffff))
    pack_into('<I',output,REF,ROM+ROW)
    return bytes(output)


if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('output',type=Path)
    p.add_argument('--font',default=FONT)
    a=p.parse_args()
    patched=build(a.source.read_bytes(),a.font)
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
