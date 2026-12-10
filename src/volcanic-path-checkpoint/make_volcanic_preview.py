#!/usr/bin/env python3
"""Make a preview from unmodified emulator frame captures."""
from argparse import ArgumentParser
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

def main():
    parser = ArgumentParser(description=__doc__)
    for name in ('control','final','output'):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    cards = (
        ('Mia opens the passage', args.final / 'mia-9.png'),
        ('Triton clears the route', args.final / 'triton-0.png'),
        ('Before: duplicate subtitle', args.control / 'banner.png'),
        ('After: English banner only', args.final / 'banner.png'),
        ('Native game save', args.final / 'saved.png'),
        ('Cold Continue in the cavern', args.final / 'reopened.png'),
    )
    atlas = Image.new('RGB', (1024, 1196), '#10182b')
    draw = ImageDraw.Draw(atlas)
    def font(n):
        return ImageFont.truetype('DejaVuSans-Bold.ttf', n)
    draw.text((24, 17), 'Legendz  /  Volcanic Path', font=font(31), fill='#f1eddf')
    draw.text((26, 56), 'Desktop mGBA captures · project verification: 4 of 10 milestones', font=font(17), fill='#b9cced')
    for index, (caption, path) in enumerate(cards):
        x = 24 + 496*(index % 2)
        y = 93 + 361*(index//2)
        draw.text((x, y), caption, font=font(19), fill='#f1eddf')
        im = Image.open(path).convert('RGB')
        if im.size != (240,160):
            raise ValueError(f'Unexpected emulator resolution: {path}')
        atlas.paste(im.resize((480,320),Image.Resampling.NEAREST), (x,y+27))
    atlas.save(args.output)

if __name__ == '__main__':
    main()
