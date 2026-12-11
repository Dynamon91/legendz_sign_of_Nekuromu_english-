#!/usr/bin/env python3
"""Reserve four battle glyph slots for a single readable ': No move' banner."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from
from PIL import Image, ImageDraw, ImageFont

BASE = "5c292b18ce90da407ad21f07312761b9fcf88ca277d3e2cc7a5e44cb15235ad7"
ROM = 0x08000000
ROWS = ((0xfc9568, 0x336d1e, 0xffec), (0xfc956c, 0x336d34, 0xffeb))
STOCK = (0xec, 0, 0xb1, 0x2e3, 0, 0x2e1, 0x2e3, 0x2ea, 0x2d9)
FONT = Path("/usr/share/fonts/truetype/liberation2/LiberationSans-BoldItalic.ttf")
FIRST = 0x320

def fit(src, font=FONT):
    if sha256(src).hexdigest() != BASE:
        raise ValueError("Expected the restored preview with the original No move candidate.")
    desc, gfx = (x - ROM for x in unpack_from('<2I', src, 0xfc81d4))
    widths = unpack_from('<I', src, 0xfc81e0)[0] - ROM
    if (desc, gfx, widths) != (0x1731000, 0x1720000, 0x2cff42):
        raise ValueError("Unexpected battle font tables.")
    end = unpack_from('<H', src, gfx)[0]
    start = gfx + 2 + end
    if end != 0xffe0 or start + 512 >= desc or src[start:start+512] != b'\xff'*512:
        raise ValueError("Scratch tile space is occupied.")
    font = ImageFont.truetype(str(font), 12)
    text = ": No move"
    x0,y0,x1,y1 = font.getbbox(text)
    if (x1-x0,y1-y0) != (58,9):
        raise ValueError("Font metrics changed.")
    mask = Image.new("L", (64,16))
    ImageDraw.Draw(mask).text((-x0, 4-y0), text, 255, font=font)
    mask = mask.point(lambda v: 15 if v >= 112 else 0)
    out = bytearray(src)
    donor = desc + 20*0x1a9
    tiles = bytearray()
    for i in range(4):
        loc = desc + 20*(FIRST+i)
        if src[loc:loc+20] != b'\xff'*20:
            raise ValueError("Battle glyph descriptor collision.")
        ids = []
        for y in (0, 8):
            for x in (16*i, 16*i+8):
                ids.append((end+len(tiles))//32)
                px = mask.crop((x,y,x+8,y+8)).tobytes()
                tiles.extend(a | (b<<4) for a,b in zip(px[::2],px[1::2]))
        out[loc:loc+12] = src[donor:donor+12]
        pack_into('<4H', out, loc+12, *ids)
        out[widths+FIRST+i] = 16
    out[start:start+len(tiles)] = tiles
    for ref, row, actor in ROWS:
        if unpack_from('<I', src, ref) != (ROM+row,) or unpack_from('<11H', src, row) != (actor,*STOCK,0xffff):
            raise ValueError("Unexpected source speech record.")
        pack_into('<5H', out, row+2, *range(FIRST,FIRST+4), 0xffff)
    return bytes(out)

if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path)
    p.add_argument("output",type=Path)
    p.add_argument("--font",type=Path,default=FONT)
    a = p.parse_args()
    patched = fit(a.source.read_bytes(), a.font)
    with a.output.open("xb") as f:
        f.write(patched)
    print(sha256(patched).hexdigest())
