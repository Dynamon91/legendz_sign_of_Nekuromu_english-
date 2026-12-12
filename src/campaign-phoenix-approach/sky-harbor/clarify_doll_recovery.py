#!/usr/bin/env python3
"""Make the shared save-refusal pages accurate for both Reborn and Auto-Quest."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, unpack
from PIL import Image, ImageDraw, ImageFont

BASE='719d34f3afb6893188d24da70b862fa9b95b9de442709d41f4e6bfc44f7b89d9'
PAGES=(
    (0x1301000,'d78f004b5c4cb32ed645003832460b857ee9430f96c5e3da7a38c0549e688be9',99,'Restart to load your last save.'),
    (0x1313c00,'0b2521001b18f8d1fb4f527c86c85160a6d5c9518baf9357b02e9fa6aad0f587',69,'The Doll update was not saved.'),
)
WIDTH=240
ROWS=13
LEFT=18
RIGHT=221

def build(src):
    if sha256(src).hexdigest()!=BASE:
        raise ValueError('Expected the verified Gray Cave development base.')
    out=bytearray(src)
    font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',11)
    for offset,digest,y,label in PAGES:
        if sha256(src[offset:offset+0x12c00]).hexdigest()!=digest:
            raise ValueError('Unexpected recovery artwork.')
        if font.getlength(label)>RIGHT-LEFT:
            raise ValueError('Caption width exceeds the recovery panel.')
        # Write only the existing message line. Keep palette/color self-contained;
        # the bitmap renderer and all save/restart code are untouched.
        region=Image.new('RGB',(RIGHT-LEFT+1,ROWS),'#202f40')
        ImageDraw.Draw(region).text((0,0),label,font=font,fill='#edf5ff',anchor='lt')
        for row in range(ROWS):
            pixels=[region.getpixel((x,row)) for x in range(region.width)]
            raw=pack(f'<{len(pixels)}H',*((r>>3)|((g>>3)<<5)|((b>>3)<<10) for r,g,b in pixels))
            p=offset+2*((y+row)*WIDTH+LEFT)
            # Original rows in this rectangle must be only the existing label and its
            # antialiasing over the same uniform panel; exact page hash enforces it.
            out[p:p+len(raw)]=raw
    return bytes(out)

if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
