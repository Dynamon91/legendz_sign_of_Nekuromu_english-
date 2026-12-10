#!/usr/bin/env python3
"""Make a screenshot contact sheet from the matched emulator captures."""
from argparse import ArgumentParser
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('captures',type=Path)
    parser.add_argument('output',type=Path)
    a=parser.parse_args()
    cards=(
        ('Geyser, cleaned', 'g-final.png'),
        ('Desert, cleaned', 'desert-nezad.png'),
        ('Nezad Village arrival', 'arrival-nezad.png'),
        ('The Elder’s account', 'elder-nezad.png'),
        ('A Dwarf flees through town', 'ns7.png'),
        ('Cold Continue in Nezad', 'reopen-verified.png'),
    )
    atlas=Image.new('RGB',(1024,1180),'#10182b')
    draw=ImageDraw.Draw(atlas)
    def font(n):
        return ImageFont.truetype('DejaVuSans-Bold.ttf',n)
    draw.text((24,17),'Legendz  /  Nezad Village',font=font(31),fill='#f1eddf')
    draw.text((26,56),'Desktop mGBA captures · project verification: 4 of 10 milestones',font=font(17),fill='#b9cced')
    for i,(caption,src) in enumerate(cards):
        x,y=24+496*(i%2),93+354*(i//2)
        draw.text((x,y),caption,font=font(19),fill='#f1eddf')
        im=Image.open(a.captures/src).convert('RGB')
        if im.size!=(240,160):
            raise ValueError(f'Unexpected emulator resolution: {src}')
        atlas.paste(im.resize((480,320),Image.Resampling.NEAREST),(x,y+27))
    atlas.save(a.output)

if __name__=='__main__':
    main()
