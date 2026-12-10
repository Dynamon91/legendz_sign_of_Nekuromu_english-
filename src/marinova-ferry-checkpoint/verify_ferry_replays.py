#!/usr/bin/env python3
"""Check screenshot regions and that English-only edits did not alter the save."""
from hashlib import sha256
from pathlib import Path
from PIL import Image,ImageChops
import sys
a,b=map(Path,sys.argv[1:3])
def diff(name):
    x,y=[Image.open(p/(name+'.png')).convert('RGB') for p in (a,b)]
    assert x.size==y.size==(240,160)
    return ImageChops.difference(x,y).getbbox()
for n,zone in [('village-banner',(0,144,240,160)),('harbor-banner',(0,144,240,160))]:
    d=diff(n)
    if d is None or any(d[i]<zone[i] for i in (0,1)) or any(d[i]>zone[i] for i in (2,3)):
        raise ValueError(f'Unexpected changes in {n}: {d}')
    print(n,d)
for n in ('leila-0','leila-38','leila-45','ferry-yes-cursor',
          'ferry-accepted','harbor-0','harbor-5','harbor-field','game-saved'):
    if diff(n) is not None:
        raise ValueError(f'Unexpected changes in {n}')
x,y=[(p/'harbor.sav').read_bytes() for p in (a,b)]
if x!=y or len(x)!=65536:
    raise ValueError('Native save mismatched or unexpected save size.')
print('Identical native save:',sha256(x).hexdigest())
