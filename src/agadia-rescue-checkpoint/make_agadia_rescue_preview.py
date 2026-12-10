#!/usr/bin/env python3
"""Compose nearest-neighbor pictures captured in mGBA."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import sys
a=Path(sys.argv[1])
cards=[
 ('First Agadia encounter','completed-en/hellhound-1-dialogue.png'),
 ('Level-up caption in English','completed-en/stat-speed.png'),
 ('Chimera’s boss fight','completed-en/chimera-battle.png'),
 ('Chimera’s Fire Crystal reward','reward-en/fire-crystal.png'),
 ('Water terrain header','water-qa/after-14.png'),
 ('The Chief’s next lead','reward-en/volcano.png'),
 ('Game saved','reward-en/saved.png'),
 ('Cold Continue in the Chief’s house','chief-cold-final.png'),
]
out=Image.new('RGB',(1016,1524),'#14202b')
d=ImageDraw.Draw(out)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
d.text((20,16),'Legendz: Agadia Village rescued',font=ImageFont.truetype(font,24),fill='#eaf4fb')
f=ImageFont.truetype(font,16)
for i,(label,n) in enumerate(cards):
 x=20+(i%2)*496;y=58+(i//2)*365
 d.text((x,y),label,font=f,fill='#dceaf5')
 shot=Image.open(a/n).convert('RGB')
 if shot.size!=(240,160):
  raise ValueError(f'Unexpected emulator viewport: {n}')
 out.paste(shot.resize((480,320),Image.Resampling.NEAREST),(x,y+27))
out.save(sys.argv[2],optimize=True)
