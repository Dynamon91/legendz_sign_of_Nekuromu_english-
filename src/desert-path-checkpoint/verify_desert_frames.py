#!/usr/bin/env python3
"""Verify the known paired mGBA captures for the Desert Path checkpoint."""
from argparse import ArgumentParser
from pathlib import Path
from PIL import Image,ImageChops

def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('captures',type=Path)
    a=parser.parse_args().captures
    pairs=(
        ('control/e3','final/e3',(108,146,223,160)),
        ('paired-control/d3','new-paired/d3',(0,24,42,45)),
        ('paired-control/p1','new-paired/p1',(125,146,223,160)),
        ('drop-nezad','drop-final',(74,146,239,160)),
        ('paired-control/item2','new-paired/item2',None),
        ('paired-control/reopened','new-paired/reopened',None),
        ('new-short-control/short-end','new-final/short-end',(60,146,239,160)),
        ('new-short-control/short-items','new-final/short-items',None),
        ('new-short-control/reopened','new-final/reopened',None),
    )
    for before,after,expected in pairs:
        m,n=(Image.open(a/f'{k}.png').convert('RGB') for k in (before,after))
        assert m.size==n.size==(240,160)
        actual=ImageChops.difference(m,n).getbbox()
        assert actual==expected,(after,actual)
        print(after,actual)
if __name__=='__main__':
    main()
