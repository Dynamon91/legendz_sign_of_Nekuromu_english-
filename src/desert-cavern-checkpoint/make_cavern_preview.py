#!/usr/bin/env python3
"""Lay out six unmodified mGBA captures."""
from argparse import ArgumentParser
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont

def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('control',type=Path)
    parser.add_argument('localized',type=Path)
    parser.add_argument('output',type=Path)
    a=parser.parse_args()
    cards=(
        ('Chest before','opened',a.control),
        ('Chest after: Element Orb','opened',a.localized),
        ('Defeat before','loss',a.control),
        ('Defeat after: You lost…','loss',a.localized),
        ('Inventory: one Element Orb','chest-inventory',a.localized),
        ('Continued in Desert Path','reopened',a.localized),
    )
    atlas=Image.new('RGB',(1024,1180),'#10182b')
    d=ImageDraw.Draw(atlas)
    def font(n):
        return ImageFont.truetype('DejaVuSans-Bold.ttf',n)
    d.text((24,17),'Legendz  /  Desert Path Cavern',font=font(31),fill='#f1eddf')
    d.text((26,56),'Desktop mGBA captures · project verification: 4 of 10 milestones',font=font(17),fill='#b9cced')
    for i,(label,name,folder) in enumerate(cards):
        x,y=24+496*(i%2),93+354*(i//2)
        d.text((x,y),label,font=font(19),fill='#f1eddf')
        im=Image.open(folder/f'{name}.png').convert('RGB')
        assert im.size==(240,160)
        atlas.paste(im.resize((480,320),Image.Resampling.NEAREST),(x,y+27))
    atlas.save(a.output)

if __name__=='__main__':
    main()
