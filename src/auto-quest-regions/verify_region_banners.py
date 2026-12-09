"""Check actual mGBA frames from all three stock banner layouts."""
from pathlib import Path
from PIL import Image,ImageChops
from argparse import ArgumentParser

BANNER=(12,2,116,26)

def verify(q):
    for i in range(3):
        for stage in ('','menu-','card-'):
            a,b=(Image.open(q/f'{r}-{stage}{i}.png').convert('RGB') for r in ('before','after'))
            assert a.size==b.size==(240,160)
            d=ImageChops.difference(a,b)
            change=i!=0 and stage!='card-'
            assert bool(d.getbbox())==change,(i,stage)
            d.paste((0,0,0),BANNER)
            assert d.getbbox() is None,(i,stage)
    print('All nine frame pairs passed. Differences are confined to the two region banners.')

if __name__=='__main__':
    a=ArgumentParser(description=__doc__)
    a.add_argument('captures',type=Path)
    verify(a.parse_args().captures)
