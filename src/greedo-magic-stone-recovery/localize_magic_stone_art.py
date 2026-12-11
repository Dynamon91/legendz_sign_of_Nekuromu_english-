#!/usr/bin/env python3
"""Replace the Japanese Magic Stone stat burst with two English lines."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

BASES = {
    '1305a94c5cdb5c1996da0604b09afc2f67c292ee077266ded4f9adfae1e426bc',
    'bbfe04188a9ca8e14a29acd459cb67839c0b887414aa3427474655caf860c95a',
}
START = 0x32b99a
# The existing OBJ loader expands a transparent tile into three more slots.
STORED_TILES = (0, *range(1, 7), *range(9, 15), *range(16, 32))
ORIGINAL = 'a09be2f1cb11fee411c9edda4d0e460334b76183d28f1f733d1749d898f13296'
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'


def make_art(font_path):
    out = Image.new('L', (64, 32))
    for label, size, cy in [('Magic', 13, 8), ('up!', 15, 23)]:
        f = ImageFont.truetype(font_path, size)
        x0, y0, x1, y1 = f.getbbox(label)
        w, h = x1-x0, y1-y0
        mask = Image.new('L', out.size)
        ImageDraw.Draw(mask).text(((64-w)//2-x0, cy-h//2-y0), label, font=f, fill=255)
        mask = mask.point(lambda v: 255 if v >= 100 else 0)
        box = mask.getbbox()
        assert 10 <= box[0] < box[2] <= 54
        assert 1 <= box[1] < box[3] <= 31
        outline = mask.filter(ImageFilter.MaxFilter(3))
        shadow = Image.new('L', out.size)
        shadow.paste(outline, (1, 1))
        out.paste(1, mask=shadow)
        out.paste(1, mask=outline)
        for y in range(box[1], box[3]):
            fg = (15, 13, 12, 11, 10, 6)[min(5, (y-box[1])*6//max(1, box[3]-box[1]))]
            for x in range(box[0], box[2]):
                if mask.getpixel((x,y)):
                    out.putpixel((x,y),fg)
    return out


def build(rom, font_path):
    if sha256(rom).hexdigest() not in BASES:
        raise ValueError('Use the verified Muspel development build.')
    size = 32*len(STORED_TILES)
    if sha256(rom[START:START+size]).hexdigest() != ORIGINAL:
        raise ValueError('Unexpected original Magic Stone art.')
    art = make_art(font_path)
    tiles = []
    for i in range(32):
        x,y = i%8*8,i//8*8
        pixels = art.crop((x,y,x+8,y+8)).tobytes()
        tiles.append(bytes(a|(b<<4) for a,b in zip(pixels[::2],pixels[1::2])))
    if any(tiles[i] != bytes(32) for i in (0,7,8,15)):
        raise ValueError('Art crosses the native blank tile slots.')
    return rom[:START]+b''.join(tiles[i] for i in STORED_TILES)+rom[START+size:]


if __name__ == '__main__':
    p = ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('output', type=Path)
    p.add_argument('--font', default=FONT)
    a = p.parse_args()
    patched = build(a.source.read_bytes(), a.font)
    with a.output.open('xb') as f:
        f.write(patched)
    print(sha256(patched).hexdigest())
