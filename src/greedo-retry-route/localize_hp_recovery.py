#!/usr/bin/env python3
"""Localize the HP recovery suffix without moving the native cyan amount."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from
from PIL import Image, ImageDraw, ImageFont

BASE='37eae559ee0aad66e086ca8999d19fdb6155e8ea6f62a81d0d8c2638f1a286a2'
ROM=0x08000000
D,G,W=0x1731000,0x1720000,0x2cff42
REF,OLD,ROW=0xfc95e0,0x336f4e,0x1fbbd00
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans-BoldOblique.ttf'


def build(source, font_path):
    if sha256(source).hexdigest()!=BASE:
        raise ValueError('Expected the verified Ancient City rematch development ROM.')
    if tuple(unpack_from('<I',source,p)[0]-ROM for p in (0xfc81d4,0xfc81d8,0xfc81e0))!=(D,G,W):
        raise ValueError('Unexpected battle font tables.')
    if unpack_from('<I',source,REF)!=(ROM+OLD,) or unpack_from('<4H',source,OLD)!=(0xf3,0xf4,0xc6,0xffff):
        raise ValueError('Unexpected native HP recovery suffix.')
    advances=(16,16,10)
    if tuple(source[W+j] for j in (0xf3,0xf4,0xc6))!=advances:
        raise ValueError('Unexpected recovery caption width.')
    output=bytearray(source)

    def allocate(at,data):
        if source[at:at+len(data)]!=b'\xff'*len(data):
            raise ValueError(f'Occupied reservation: {at:#x}')
        output[at:at+len(data)]=data

    font=ImageFont.truetype(font_path,11)
    label='HP up!'
    left,top,right,bottom=font.getbbox(label)
    if right-left>42 or bottom-top>12:
        raise ValueError('Recovery art exceeds its native box.')
    mask=Image.new('L',(42,16))
    ImageDraw.Draw(mask).text((-left,3-top),label,255,font=font)
    art=mask.point(lambda n:15 if n>=100 else 0)
    alias_start,next_tile=0x335,0x81f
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
    allocate(ROW,pack('<4H',alias_start,alias_start+1,alias_start+2,0xffff))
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
