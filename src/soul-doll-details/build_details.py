"""Repaint the five stat labels on the Soul Doll Details screen."""
import argparse
import hashlib
import struct
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from lz_utils import pack_literals, unpack_lz

BASE_HASH = 'dbf0d96672bf8f2afb8461a7d42195407a4a553fbae8c8b5c0b8681d3504bea3'
ROM = 0x08000000
STOCK, COPY = 0x631CB4, 0x178A000
REFS = (0xD96B8, 0xDC028)
FIRST = 0x299
# The game generates this part of BG3's tilemap. Some cells intentionally
# reuse tiles, most notably Defense's glyph strips in Magic Defense.
MAP = {
    88: (0x2a9, 0x2aa, 0x2ab),
    96: (0x2ac, 0x2ad, 0x2ae, 0x2af),
    104: (0x2b0, 0x2b1, 0x2b2, 0x2b3),
    112: (0x2b4, 0x2b5, 0x2b6, 0x2b7),
    120: (0x2b8, 0x2b9, 0x2ba, 0x2bb, 0x2af),
    128: (0x2bc, 0x2b0, 0x2bd, 0x2b2, 0x2b3),
    136: (0x2be, 0x2bf, 0x2c0, 0x2c1),
    144: (0x2c2, 0x2c3, 0x2c4, 0x2c5),
}

def generate(font_path):
    font = ImageFont.truetype(str(font_path), 8)
    mask = Image.new('L', (40, 64))
    for label, x, y, width in (
        ('Attack', 1, 92, 22), ('Defense', 1, 105, 29),
        ('Magic', 1, 117, 29), ('M', 1, 129, 6),
        ('Defense', 9, 129, 29), ('Speed', 1, 141, 29),
    ):
        l,t,r,b = font.getbbox(label)
        glyph = Image.new('L', (r-l, b-t))
        ImageDraw.Draw(glyph).text((-l,-t), label, font=font, fill=255)
        glyph = glyph.resize((min(width,glyph.width),6), Image.Resampling.LANCZOS)
        glyph = glyph.point(lambda p: 255 if p >= 108 else 0)
        mask.paste(glyph,(x,y-88))
    pix = Image.new('L', mask.size)
    pix.paste(1, (0,0,40,64), mask.filter(ImageFilter.MaxFilter(3)))
    for y in range(mask.height):
        for x in range(mask.width):
            if mask.getpixel((x,y)):
                pix.putpixel((x,y),(9,9,8,7,7,6)[(y+88-105)%12 % 6])
    assert not pix.getbbox() or pix.getbbox()[2] <= 40
    out = {}
    represented = Image.new('L',pix.size)
    for y,row in MAP.items():
        for i,k in enumerate(row):
            box=(8*i,y-88,8*i+8,y-80)
            tile = pix.crop(box)
            represented.paste(tile,box)
            p=tile.tobytes()
            packed=bytes(a|(b<<4) for a,b in zip(p[::2],p[1::2]))
            if k in out:
                assert out[k]==packed, f'Shared tile {k:x} differs at y={y}'
            out[k]=packed
    assert pix.tobytes()==represented.tobytes(), 'Text goes into a missing tile'
    return out

def patch(src, font_path):
    assert hashlib.sha256(src).hexdigest()==BASE_HASH
    out=bytearray(src)
    tiles=bytearray(unpack_lz(src,STOCK))
    assert len(tiles)==0x5a0
    for idx, packed in generate(font_path).items():
        offset=(idx-FIRST)*32
        assert set(v for x in tiles[offset:offset+32] for v in (x>>4,x&15))<={0,1,6,7,8,9,10}
        tiles[offset:offset+32]=packed
    blob=pack_literals(tiles)
    assert unpack_lz(blob,0)==tiles
    assert COPY+len(blob) <= 0x178B000
    assert src[COPY:COPY+len(blob)]==b'\xff'*len(blob)
    out[COPY:COPY+len(blob)]=blob
    for ref in REFS:
        assert struct.unpack_from('<I',src,ref)[0]==ROM+STOCK
        struct.pack_into('<I',out,ref,ROM+COPY)
    return out

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('output',type=Path)
    p.add_argument('--font',type=Path,required=True)
    arg=p.parse_args()
    patched=patch(arg.source.read_bytes(),arg.font)
    with arg.output.open('xb') as f:
        f.write(patched)
