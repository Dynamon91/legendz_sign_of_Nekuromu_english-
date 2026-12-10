#!/usr/bin/env python3
"""Compose nearest-neighbor pictures captured in mGBA."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import sys
a=Path(sys.argv[1])
cards=[
 ('Battle Items in English','boss-items.png'),
 ('Elemental follow-up','effect-en/3468.png'),
 ('Centaur victory reward','proof-en/xp.png'),
 ('Proof of the Saga','proof-en/proof-item.png'),
 ('Odo guides the party','proof-en/odo.png'),
 ('Cold Continue at the Lighthouse','reopened-light/reopen.png'),
]
out=Image.new('RGB',(1016,1159),'#14202b')
d=ImageDraw.Draw(out)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
d.text((20,16),'Legendz: Centaur and the Proof of the Saga',font=ImageFont.truetype(font,24),fill='#eaf4fb')
f=ImageFont.truetype(font,16)
for i,(label,n) in enumerate(cards):
 x=20+(i%2)*496;y=58+(i//2)*365
 d.text((x,y),label,font=f,fill='#dceaf5')
 shot=Image.open(a/n).convert('RGB')
 if shot.size!=(240,160):
  raise ValueError(f'Unexpected emulator viewport: {n}')
 out.paste(shot.resize((480,320),Image.Resampling.NEAREST),(x,y+27))
out.save(sys.argv[2],optimize=True)
