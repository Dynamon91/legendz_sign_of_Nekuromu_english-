#!/usr/bin/env python3
"""Lay out six actual game captures without modifying their pixels."""
from argparse import ArgumentParser
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont

def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('captures',type=Path)
    parser.add_argument('output',type=Path)
    a=parser.parse_args()
    cards=(
        ('Kalahari West, cleaned','final/e3.png'),
        ('Dwarf battle, cleaned Wasteland banner','new-final/short-wasteland.png'),
        ('Reward: Stone Cure','drop-final.png'),
        ('Alternate reward: Power Stone','new-final/short-end.png'),
        ('The gate now leads into Desert Path','new-final/short-passage.png'),
        ('Cold Continue in Desert Path','new-final/reopened.png'),
    )
    atlas=Image.new('RGB',(1024,1180),'#10182b')
    d=ImageDraw.Draw(atlas)
    def font(n):
        return ImageFont.truetype('DejaVuSans-Bold.ttf',n)
    d.text((24,17),'Legendz  /  Desert Path',font=font(31),fill='#f1eddf')
    d.text((26,56),'Desktop mGBA captures · project verification: 4 of 10 milestones',font=font(17),fill='#b9cced')
    for i,(label,name) in enumerate(cards):
        x,y=24+496*(i%2),93+354*(i//2)
        d.text((x,y),label,font=font(19),fill='#f1eddf')
        im=Image.open(a.captures/name).convert('RGB')
        if im.size!=(240,160):
            raise ValueError(f'Unexpected emulator resolution: {name}')
        atlas.paste(im.resize((480,320),Image.Resampling.NEAREST),(x,y+27))
    atlas.save(a.output)

if __name__=='__main__':
    main()
