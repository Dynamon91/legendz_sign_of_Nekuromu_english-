#!/usr/bin/env python3
"""Check that paired native mGBA captures only change their intended labels."""
from argparse import ArgumentParser
from pathlib import Path
from PIL import Image,ImageChops

def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('captures',type=Path)
    a=parser.parse_args()
    pairs=(
        ('g-volcanic','g-final',(0,24,56,45)),
        ('desert-volcanic','desert-nezad',(0,24,41,45)),
        ('arrival-volcanic','arrival-nezad',(84,3,223,160)),
        ('elder-volcanic','elder-nezad',(72,103,112,114)),
    )
    for before,after,expected in pairs:
        left,right=(Image.open(a.captures/f'{k}.png').convert('RGB') for k in (before,after))
        assert left.size==right.size==(240,160)
        diff=ImageChops.difference(left,right)
        assert diff.getbbox()==expected, (after,diff.getbbox())
        if after=='arrival-nezad':
            assert not diff.crop((0,16,240,144)).getbbox(), 'Changed village art'
        print(after, expected)
if __name__=='__main__':
    main()
