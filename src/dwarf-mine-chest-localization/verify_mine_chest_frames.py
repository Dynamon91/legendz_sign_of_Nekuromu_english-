#!/usr/bin/env python3
"""Compare artifacts from matched controller-only pickup and restart replays."""
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw

for item, inventory in (('aroma','item-list'), ('ward','ward-inventory')):
    pre, post = Path(item+'7'), Path(item+'8')
    for name in (item+'-before',inventory,'cold-field','cold-inventory'):
        assert ImageChops.difference(Image.open(pre/(name+'.png')),
                                     Image.open(post/(name+'.png'))).getbbox() is None, name
    a = Image.open(pre/(item+'-caption.png'))
    b = Image.open(post/(item+'-caption.png'))
    diff = ImageChops.difference(a,b)
    # The continue marker animates once text completes; shorter text shifts its phase.
    ImageDraw.Draw(diff).rectangle((216,143,239,159), fill=(0,0,0))
    rect = diff.getbbox()
    assert rect and rect[0]>=70 and rect[1]>=137 and rect[2]<=210 and rect[3]<=155, rect
    assert (pre/'result.sav').read_bytes() == (post/'result.sav').read_bytes(), item
    assert (pre/'cold.sav').read_bytes() == (post/'cold.sav').read_bytes(), item
    print(item, 'matched native field, inventory and save bytes; text difference', rect)
