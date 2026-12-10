"""Combine captured mGBA frames at exactly 240x160 without altering gameplay pixels."""
from PIL import Image, ImageDraw

CARDS=(
    ('harpy150/3840.png','Harpy hatch: 150 coins'),
    ('cold-new-harpy-mixed/3155.png','Cold boot: Harpy restored'),
    ('return-harpy/9050.png','Wind Lea: 50 XP, no item'),
    ('return-harpy/9205.png','Harpy after the reward'),
    ('mermaid200/3840.png','Mermaid hatch: 200 coins'),
    ('cold-new-mermaid-mixed/3155.png','Cold boot: Mermaid restored'),
    ('return-mermaid/9360.png','Wind Lea: 55 XP and Magnifier'),
    ('return-mermaid/9515.png','Mermaid after the reward'),
)
out=Image.new('RGB',(960,362),(11,18,26)); draw=ImageDraw.Draw(out)
for i,(path,label) in enumerate(CARDS):
    x,y=i%4*240,i//4*181
    panel=Image.open(path)
    assert panel.size==(240,160)
    out.paste(panel,(x,y))
    draw.text((x+4,y+163),label,'white')
out.save('harpy-mermaid-ownership.png',optimize=True)
