#!/usr/bin/env python3
"""Compose nearest-neighbor pictures from captured mGBA frames."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import sys
guide=Path(sys.argv[1])
panels=[
 ('Prairies','en-prairies/prairies.png'),
 ('Seventh Shrine','en-shrine/shrine.png'),
 ('Seaside Path','en-seaside/seaside.png'),
 ('Cave battle','cave-banner.png'),
 ('Seaside Path save','en-seaside/saved.png'),
 ('Continued from a cold start','en-reopen/reopen.png'),
]
out=Image.new('RGB',(1016,1159),'#14202b')
d=ImageDraw.Draw(out)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
d.text((20,16),'Legendz: Coastal checkpoint',font=ImageFont.truetype(font,24),fill='#eaf4fb')
f=ImageFont.truetype(font,15)
for i,(label,path) in enumerate(panels):
 x=20+(i%2)*496
 y=58+(i//2)*365
 d.text((x,y),label,font=f,fill='#dceaf5')
 p=Image.open(guide/path).convert('RGB')
 if p.size!=(240,160):
  raise ValueError(f'Unexpected emulator viewport for {path}')
 out.paste(p.resize((480,320),Image.Resampling.NEAREST),(x,y+27))
out.save(sys.argv[2],optimize=True)
