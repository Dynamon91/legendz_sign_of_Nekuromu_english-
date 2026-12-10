"""Generate two 240×160 recovery pages for the guarded Reborn save."""
from pathlib import Path
from struct import pack
from PIL import Image, ImageDraw, ImageFont

FONT_DIR=Path("/usr/share/fonts/truetype/dejavu")


def screen(confirm):
    im=Image.new("RGB",(240,160),"#101722")
    d=ImageDraw.Draw(im)
    d.rectangle((0,0,239,3),fill="#f4b75f")
    d.rounded_rectangle((8,13,231,151),radius=8,fill="#202f40",outline="#53697c")

    def draw(x,y,s,size=12,color="#edf5ff",bold=False,limit=202):
        f=ImageFont.truetype(str(FONT_DIR/("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf")),size)
        assert f.getlength(s)<=limit,(s,f.getlength(s),limit)
        d.text((x,y),s,font=f,fill=color,anchor="lt")

    draw(18,23,"Soul Doll recovery",10,"#f4b75f",True)
    draw(18,42,"Restart the game?" if confirm else "Reborn save stopped",16,bold=True)
    lines=("This new Doll was not saved.","Restart to load your last save.",
           "Other unsaved progress will be lost.") if confirm else (
           "The new Doll couldn't be saved.","Your last campaign save is intact.",
           "Restart before trying Reborn again.")
    for i,line in enumerate(lines):
        draw(18,69+15*i,line,11)

    def prompt(x,key,label):
        d.rounded_rectangle((x,122,x+17,139),radius=4,fill="#f4b75f")
        draw(x+5,126,key,10,"#172332",True,11)
        draw(x+23,125,label,12,bold=True,limit=150)

    prompt(18,"A","Restart" if confirm else "Review restart")
    if confirm:
        prompt(126,"B","Back")
    return im


def bitmap(confirm):
    raw=screen(confirm).tobytes()
    return b"".join(pack("<H",(r>>3)|((g>>3)<<5)|((b>>3)<<10))
                    for r,g,b in zip(raw[0::3],raw[1::3],raw[2::3]))
