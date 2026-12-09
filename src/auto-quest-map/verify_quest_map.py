"""Check frame-matched before/after captures and all 73 site-card samples."""
import argparse
from pathlib import Path
from PIL import Image,ImageChops

TITLE=(8,104,82,119)
STATS=((8,120,32,136),(62,120,88,136),(8,136,40,152))
BANNER=(12,2,116,26)
COMMANDS=(165,74,240,136)
def image(root,name):
    im=Image.open(root/f'{name}.png').convert('RGB')
    assert im.size==(240,160)
    return im

def unchanged(a,b,boxes):
    delta=ImageChops.difference(a,b)
    for box in boxes:delta.paste((0,0,0),box)
    assert delta.getbbox() is None

def verify(q):
    a,b=(image(q,f'{r}-final-i') for r in ('before','after'))
    unchanged(a,b,(TITLE,*STATS))
    for box in (TITLE,*STATS):
        assert a.crop(box).tobytes()!=b.crop(box).tobytes()
    a,b=(image(q,f'{r}-final-c') for r in ('before','after'))
    unchanged(a,b,(BANNER,COMMANDS))
    first=image(q,'sites/0')
    all_names=set()
    for i in range(73):
        row=image(q,f'sites/{i}')
        unchanged(first,row,(TITLE,))
        bio=row.crop(TITLE).tobytes()
        assert bio not in all_names,i
        all_names.add(bio)
    print('73 distinct card labels. Native map, stars, duration, and level pixels are unchanged.')
if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('captures',type=Path)
    verify(a.parse_args().captures)
