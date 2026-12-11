#!/usr/bin/env python3
"""Use the native inventory name Flame Card in the battle Found ticker."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from
from PIL import Image, ImageDraw, ImageFont

BASE = 'f4bc4ac8b9a9d2428d7a6c416091afab9536c19821f78c51b29ac21ff1dcacfa'
ROM = 0x08000000
ENTRY, PRIOR = 0x108d04, 0x09e99001
HOOK, ROW, TEXT = 0x1e99900, 0x1e99930, 0x1e96aa0
STOCK, NATIVE = 0x151d1b8, 0x1da49e

def build(source):
    if sha256(source).hexdigest() != BASE:
        raise ValueError('Expected the verified recovered Agadia Help and Chief ROM.')
    if (unpack_from('<I', source, ENTRY) != (PRIOR,) or
        unpack_from('<I', source, STOCK) != (ROM + NATIVE,) or
        unpack_from('<8H', source, NATIVE) != (0x1e, 0x19, 5, 0x19, 0x57, 0xc1, 0x8f, 0xffff)):
        raise ValueError('Unexpected native Flame Card record or previous item hook.')
    output = bytearray(source)
    def allocate(at, data):
        if source[at:at + len(data)] != b'\xff' * len(data):
            raise ValueError(f'Occupied reservation: {at:#x}')
        output[at:at + len(data)] = data

    # Five graphic cells preserve full-sized lettering without the wide
    # per-letter advances of the stock battle ticker.
    d, g = (v-ROM for v in unpack_from('<2I',source,0xfc81d4))
    if (d,g)!=(0x1731000,0x1720000):
        raise ValueError('Unexpected battle font tables.')
    f=ImageFont.truetype('/usr/share/fonts/truetype/liberation2/LiberationSans-BoldItalic.ttf',12)
    text='Flame Card'
    x0,y0,x1,y1=f.getbbox(text)
    if x1-x0>80 or not 9<=y1-y0<=10:
        raise ValueError('Unexpected Flame Card font metrics.')
    layer=Image.new('L',(80,16))
    ImageDraw.Draw(layer).text((-x0,4-y0),text,255,font=f)
    layer=layer.point(lambda p:15 if p>=108 else 0)
    glyphs=tuple(range(0x324,0x329))
    origin=0x844
    template=source[d+0x1a9*20:d+0x1a9*20+12]
    for i, glyph in enumerate(glyphs):
        codes=[]
        for y in (0,8):
            for x in (16*i,16*i+8):
                idx=origin
                origin+=1
                raw=layer.crop((x,y,x+8,y+8)).tobytes()
                allocate(g+2+idx*32,bytes(a|(b<<4) for a,b in zip(raw[::2],raw[1::2])))
                codes.append(idx)
        allocate(d+glyph*20,template+pack('<4H',*codes))
        widths=unpack_from('<I',source,0xfc81e0)[0]-ROM
        if widths!=0x2cff42: raise ValueError('Unexpected width table.')
        output[widths+glyph]=16
    allocate(TEXT,pack('<6H',*glyphs,0xffff))
    allocate(ROW, pack('<I', ROM + TEXT) + source[STOCK + 4:STOCK + 20])
    # Match item 22 only in the native battle Found renderer. All other
    # callers use the previous item lookup and see the original behavior.
    body = (0x2816, 0xd105, 0x4641, 0x4a03, 0x4291, 0xd101, 0x4802, 0x4770, 0x4b02, 0x4718)
    allocate(HOOK, pack('<10HIII', *body, 0x083371ba, ROM + ROW, PRIOR))
    pack_into('<I', output, ENTRY, ROM + HOOK + 1)
    return bytes(output)

if __name__ == '__main__':
    p = ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('output', type=Path)
    a = p.parse_args()
    patched = build(a.source.read_bytes())
    with a.output.open('xb') as f:
        f.write(patched)
    print(sha256(patched).hexdigest())
