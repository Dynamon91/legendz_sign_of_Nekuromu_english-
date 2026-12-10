#!/usr/bin/env python3
"""Compare the native Mystic Vial pickup and cold Continue captures."""
from argparse import ArgumentParser
from pathlib import Path
from PIL import Image,ImageChops

def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('control',type=Path)
    parser.add_argument('localized',type=Path)
    a=parser.parse_args()
    pairs=(('chest-a',(72,138,228,160)),('vial-info',None),('saved2',None),
           ('reopened',None),('inventory',None))
    for name,expected in pairs:
        m,n=(Image.open(d/f'{name}.png').convert('RGB') for d in (a.control,a.localized))
        assert m.size==n.size==(240,160)
        actual=ImageChops.difference(m,n).getbbox()
        assert actual==expected,(name,actual)
        print(name,actual)
if __name__=='__main__':
    main()
