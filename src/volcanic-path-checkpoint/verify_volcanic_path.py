#!/usr/bin/env python3
"""Check exact native captures for the known matched Volcanic Path replays."""
from argparse import ArgumentParser
from pathlib import Path
from PIL import Image, ImageChops

MATCH = ('chief-cold', 'marinova', 'mia-welcome', 'mia-0', 'mia-8', 'mia-9',
         'mia-11', 'mia-15', 'triton-0', 'triton-1', 'triton-2',
         'gate-crossed', 'destination', 'saved', 'reopened')

def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('control', type=Path)
    parser.add_argument('final', type=Path)
    parser.add_argument('--entrance-only', action='store_true')
    args = parser.parse_args()
    def diff(name):
        ap = args.control / f'{name}.png'
        bp = args.final / f'{name}.png'
        with Image.open(ap) as a, Image.open(bp) as b:
            assert a.size == b.size == (240,160)
            return ImageChops.difference(a.convert('RGB'), b.convert('RGB')).getbbox()
    for name in MATCH:
        assert diff(name) is None, name
    assert diff('banner') == (132,146,223,160), diff('banner')
    a = (args.control/'native.sav').read_bytes()
    b = (args.final/'native.sav').read_bytes()
    assert len(a) == len(b) == 0x10000
    changes = {i for i,(l,r) in enumerate(zip(a,b)) if l!=r}
    for path,battery in ((args.control,a),(args.final,b)):
        result = (path/'checkpoint.sav').read_bytes()
        assert len(result)==0x20000 and result[:0x10000] == battery
    if args.entrance_only:
        assert changes == {0xc,0x10,0x100c,0x1010,0x6464,0xc464}, changes
    print(f'{len(MATCH)} identical gameplay/save/reopen frames; banner differs only in the subtitle.')
    print(f'{len(changes)} native battery bytes differ. This is not a byte-identical save claim.')

if __name__ == '__main__':
    main()
