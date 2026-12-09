"""Draw high-contrast stat labels on the Soul Doll Details screen."""
import argparse
import hashlib
import struct
from pathlib import Path
from PIL import Image, ImageFilter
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

# Hand-drawn 1-bit glyphs at native resolution. Ascenders take seven
# pixels; the eighth row is reserved for descenders. No resampling or
# green dithering: white (palette 2) with the existing dark outline (3).
GLYPHS = {
    'A': ('0110','1001','1001','1111','1001','1001','1001','0000'),
    'D': ('1110','1001','1001','1001','1001','1001','1110','0000'),
    'M': ('10001','11011','10101','10101','10001','10001','10001','00000'),
    'S': ('0111','1000','1000','0110','0001','0001','1110','0000'),
    'a': ('000','000','110','001','111','101','111','000'),
    'c': ('000','000','011','100','100','100','011','000'),
    'd': ('001','001','011','101','101','101','011','000'),
    'e': ('000','000','111','101','111','100','111','000'),
    'f': ('011','010','111','010','010','010','010','000'),
    'g': ('000','000','011','101','101','011','001','110'),
    'i': ('1','0','1','1','1','1','1','0'),
    'k': ('100','100','101','101','110','101','101','000'),
    'n': ('000','000','110','101','101','101','101','000'),
    'p': ('000','000','110','101','101','110','100','100'),
    's': ('000','000','011','100','010','001','110','000'),
    't': ('10','10','11','10','10','10','01','00'),
    '.': ('0','0','0','0','0','0','1','0'),
}

def generate():
    mask = Image.new('L', (40, 64))
    for label, x, y in (
        ('Attack', 1, 92), ('Defense', 1, 104),
        ('Magic', 1, 116), ('M.', 1, 128),
        ('Defense', 9, 128), ('Speed', 1, 140),
    ):
        for c in label:
            rows = GLYPHS[c]
            for j,row in enumerate(rows):
                for i,bit in enumerate(row):
                    if bit=='1':
                        mask.putpixel((x+i,y-88+j),255)
            x += len(rows[0])+1
    pix = Image.new('L', mask.size)
    pix.paste(3, (0,0,40,64), mask.filter(ImageFilter.MaxFilter(3)))
    pix.paste(2, (0,0,40,64), mask)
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

def patch(src):
    assert hashlib.sha256(src).hexdigest()==BASE_HASH
    out=bytearray(src)
    tiles=bytearray(unpack_lz(src,STOCK))
    assert len(tiles)==0x5a0
    for idx, packed in generate().items():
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
    arg=p.parse_args()
    patched=patch(arg.source.read_bytes())
    with arg.output.open('xb') as f:
        f.write(patched)
