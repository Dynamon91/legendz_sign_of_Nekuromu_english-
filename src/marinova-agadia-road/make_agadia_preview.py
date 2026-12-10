#!/usr/bin/env python3
"""Compose nearest-neighbor pictures captured in mGBA."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import sys
a=Path(sys.argv[1])
cards=[
 ('Before Mia: the road is closed','route-gate/road-closed.png'),
 ('Mia accepts the Centaur Arrow','route-final/mia-1.png'),
 ('Agadia calls for help','route-final/mia-48.png'),
 ('Agadia Village','route-final/agadia-banner.png'),
 ('Battle item Help in English','combined-help/spirit-dew-help.png'),
 ('Battle healing text in English','combined-item/heal.png'),
 ('Centaur’s Doll Polish drop','polish-final/doll-polish.png'),
 ('Cold Continue at Agadia','reopened-agadia/reopen.png'),
]
out=Image.new('RGB',(1016,1524),'#14202b')
d=ImageDraw.Draw(out)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
d.text((20,16),'Legendz: The road from Marinova to Agadia',font=ImageFont.truetype(font,24),fill='#eaf4fb')
f=ImageFont.truetype(font,16)
for i,(label,n) in enumerate(cards):
 x=20+(i%2)*496;y=58+(i//2)*365
 d.text((x,y),label,font=f,fill='#dceaf5')
 shot=Image.open(a/n).convert('RGB')
 if shot.size!=(240,160):
  raise ValueError(f'Unexpected emulator viewport: {n}')
 out.paste(shot.resize((480,320),Image.Resampling.NEAREST),(x,y+27))
out.save(sys.argv[2],optimize=True)
