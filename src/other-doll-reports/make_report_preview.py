"""Combine authentic 240x160 gameplay captures without editing their pixels."""
from PIL import Image,ImageDraw

def preview(panels,output):
    im=Image.new("RGB",(480,181*((len(panels)+1)//2)),(13,20,29))
    d=ImageDraw.Draw(im)
    for i,(path,label) in enumerate(panels):
        x=i%2*240; y=i//2*181
        shot=Image.open(path)
        assert shot.size==(240,160)
        im.paste(shot,(x,y))
        d.text((x+4,y+163),label,'white')
    im.save(output,optimize=True)

preview((
    ("gargoyle-final/2385.png","Gargoyle: native portrait"),
    ("gargoyle-final/5020.png","Gargoyle: English diary"),
    ("harpy-final/2385.png","Harpy: native report form"),
    ("harpy-final/4555.png","Harpy: English diary"),
    ("mermaid-final/2385.png","Mermaid: native portrait"),
    ("mermaid-final/8430.png","Mermaid: English diary"),
),"three-doll-reports.png")
preview((
    ("harpy-inputs-mgba/2690.png","Old Harpy copy: blocked"),
    ("harpy-upgraded-mgba/3155.png","Migrated Harpy copy: restored"),
    ("mermaid-inputs-mgba/2690.png","Old Mermaid copy: blocked"),
    ("mermaid-upgraded-mgba/3155.png","Migrated Mermaid copy: restored"),
),"older-doll-recovery.png")
