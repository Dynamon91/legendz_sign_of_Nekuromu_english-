"""Install a test-only recovery UI over the exact bound Doll lab ROM."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack
from PIL import Image, ImageDraw, ImageFont
from keystone import Ks, KS_ARCH_ARM, KS_MODE_ARM

HERE=Path(__file__).resolve().parent
BASE="8b324cd0cc78e591034181bc8c1ee77015248f87ca3691ef0bd60718265a7a38"
ENTRY=0x09300000
HOOK=0x09802c0c
BITMAP=0x09301000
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
    draw(18,42,"Restart the game?" if confirm else "Doll save stopped",17,bold=True)
    lines=("This quest reward was not saved.","Restart to load your last save.",
           "Other unsaved progress will be lost.") if confirm else (
           "The updated Doll couldn't be saved.","Your last campaign save is intact.",
           "Restart to try the quest again.")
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

def bitmap(im):
    raw=im.tobytes()
    return b"".join(pack("<H",(r>>3)|((g>>3)<<5)|((b>>3)<<10))
                    for r,g,b in zip(raw[0::3],raw[1::3],raw[2::3]))

def build(src):
    assert sha256(src).hexdigest()==BASE
    d=bytearray(src)
    cpu=Ks(KS_ARCH_ARM,KS_MODE_ARM)
    body=bytes(cpu.asm((HERE/"recovery.s").read_text(),addr=ENTRY)[0])
    assert len(body)<BITMAP-ENTRY
    bitmaps=b"".join(bitmap(screen(x)) for x in (False,True))
    assert len(bitmaps)==2*240*160*2
    for where,data in ((ENTRY,body),(BITMAP,bitmaps)):
        o=where-0x08000000
        assert d[o:o+len(data)]==b"\xff"*len(data)
        d[o:o+len(data)]=data
    o=HOOK-0x08000000
    assert d[o:o+4]==bytes.fromhex("feffffea")
    d[o:o+4]=bytes(cpu.asm(f"b {ENTRY:#x}",addr=HOOK)[0])
    return d

if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open("xb") as f:
        f.write(patched)
