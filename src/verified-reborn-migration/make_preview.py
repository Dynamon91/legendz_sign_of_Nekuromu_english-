"""Compose genuine mGBA captures, without changing the game pixels."""
from PIL import Image,ImageDraw

panels=(("cases-griffin-mgba/2690.png","Old copy: Auto-Quest blocked"),
        ("migrated-griffin-mgba/3155.png","Upgraded copy: Griffin restored"),
        ("griffin-return/8740.png","Wind Lea: 55 XP and Magnifier"),
        ("griffin-return/8895.png","Griffin after the reward"))
image=Image.new("RGB",(480,362),(11,18,26))
draw=ImageDraw.Draw(image)
for i,(path,label) in enumerate(panels):
    x,y=i%2*240,i//2*181
    panel=Image.open(path)
    assert panel.size==(240,160)
    image.paste(panel,(x,y))
    draw.text((x+4,y+163),label,"white")
image.save("verified-migration.png",optimize=True)
