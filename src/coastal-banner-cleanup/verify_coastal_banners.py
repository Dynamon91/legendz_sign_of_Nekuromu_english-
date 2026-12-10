#!/usr/bin/env python3
"""Compare the same cold-entry frames; changes must stay in subtitle bounds."""
from pathlib import Path
from PIL import Image,ImageChops
import sys
a,b=map(Path,sys.argv[1:3])
frames={
 'prairies': (0,24,41,45),
 'shrine': (158,146,233,160),
 'seaside': (0,144,240,160), # slides; exact x at any frame can differ
}
for name,allowed in frames.items():
 p,q=(Image.open(d/f'{name}/{name}.png').convert('RGB') for d in (a,b))
 if p.size!=q.size or p.size!=(240,160):
  raise ValueError(f'Unexpected frame size: {name}')
 box=ImageChops.difference(p,q).getbbox()
 if box is None or any(box[i]<allowed[i] for i in (0,1)) or any(box[i]>allowed[i] for i in (2,3)):
  raise ValueError(f'Unexpected changed region: {name} {box}')
 print(name,box)
