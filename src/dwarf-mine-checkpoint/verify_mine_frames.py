#!/usr/bin/env python3
"""Verify the paired banner frames and cold Continue after the crystal."""
from argparse import ArgumentParser
from pathlib import Path
from PIL import Image,ImageChops

def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('captures',type=Path)
    a=parser.parse_args().captures
    pairs=(
        ('matched-cavern/east','matched-mine/east',(108,146,223,160)),
        ('matched-cavern/arrival','matched-mine/arrival',(99,145,219,160)),
        ('r-cavern/location','cold-mine/location',None),
        ('r-cavern/reopened','cold-mine/reopened',None),
    )
    for before,after,expected in pairs:
        m,n=(Image.open(a/f'{k}.png').convert('RGB') for k in (before,after))
        assert m.size==n.size==(240,160)
        actual=ImageChops.difference(m,n).getbbox()
        assert actual==expected,(after,actual)
        print(after,actual)
if __name__=='__main__':
    main()
