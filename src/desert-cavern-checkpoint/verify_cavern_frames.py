#!/usr/bin/env python3
"""Verify the paired chest and battle defeat replays."""
from argparse import ArgumentParser
from pathlib import Path
from PIL import Image,ImageChops

def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('control',type=Path)
    parser.add_argument('localized',type=Path)
    args=parser.parse_args()
    expected={
        'opened':(72,138,228,160),
        'chest-inventory':None,
        'chest-saved':None,
        'reopened':None,
        'loss':(32,2,173,16),
        'return':None,
    }
    for key,box in expected.items():
        a,b=(Image.open(folder/f'{key}.png').convert('RGB') for folder in (args.control,args.localized))
        assert a.size==b.size==(240,160)
        actual=ImageChops.difference(a,b).getbbox()
        assert actual==box,(key,actual)
        print(key,actual)
    before=(args.control/'checkpoint.sav').read_bytes()
    after=(args.localized/'checkpoint.sav').read_bytes()
    assert len(before)==0x20000 and before==after, 'Native chest route save did not match.'
    print('Chest route battery is byte-identical across builds.')
if __name__=='__main__':
    main()
