#!/usr/bin/env python3
"""Compose nearest-neighbor pictures captured in mGBA."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import sys
a=Path(sys.argv[1])
cards=[
 ('Mia’s audience','temple-en/audience-13.png'),
 ('The Proof of the Saga','temple-en/assignment-3.png'),
 ('Rockwall Cave','temple-en/cave-banner.png'),
 ('Chest reward: Spirit Dew','reward-en/reward.png'),
 ('Battle reward: unchanged','check-battle-chests/5650.png'),
 ('Cold Continue after saving','reopened-rockwall/reopen.png'),
]
out=Image.new('RGB',(1016,1159),'#14202b')
d=ImageDraw.Draw(out)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
d.text((20,16),'Legendz: Marinova Temple to Rockwall Cave',font=ImageFont.truetype(font,24),fill='#eaf4fb')
f=ImageFont.truetype(font,16)
for i,(label,n) in enumerate(cards):
 x=20+(i%2)*496;y=58+(i//2)*365
 d.text((x,y),label,font=f,fill='#dceaf5')
 shot=Image.open(a/n).convert('RGB')
 if shot.size!=(240,160):
  raise ValueError(f'Unexpected emulator viewport: {n}')
 out.paste(shot.resize((480,320),Image.Resampling.NEAREST),(x,y+27))
out.save(sys.argv[2],optimize=True)
