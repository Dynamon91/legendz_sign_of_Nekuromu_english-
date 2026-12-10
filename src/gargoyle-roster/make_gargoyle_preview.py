"""Combine unmodified live mGBA captures for the Gargoyle QA run."""
from PIL import Image,ImageDraw

cards=(('gargoyle300/3840.png','Reborn at 300 coins'),
       ('return-captures/3780.png','Diary entry: Gargoyle portrait'),
       ('return-captures/9670.png','Wind Lea: 55 XP and Magnifier'),
       ('return-captures/9825.png','Gargoyle after the reward'))
out=Image.new('RGB',(480,362),(11,18,26)); draw=ImageDraw.Draw(out)
for i,(path,label) in enumerate(cards):
    x,y=i%2*240,i//2*181
    panel=Image.open(path)
    assert panel.size==(240,160)
    out.paste(panel,(x,y))
    draw.text((x+4,y+163),label,'white')
out.save('gargoyle-roster-proof.png',optimize=True)
