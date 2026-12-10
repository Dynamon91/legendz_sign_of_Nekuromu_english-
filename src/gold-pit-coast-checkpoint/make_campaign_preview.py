"""Compose genuine native 240x160 captures for the checkpoint update."""
from argparse import ArgumentParser
from pathlib import Path
from PIL import Image,ImageDraw

parser=ArgumentParser(description=__doc__)
parser.add_argument("reborn",type=Path)
parser.add_argument("coast",type=Path)
args=parser.parse_args()
panels=((args.reborn/"24275.png","Fresh campaign: native Reborn"),
        (args.coast/"cold-command.png","Middlesouth: cold Continue"),
        ("attack-fixture-en/0270.png","English player attack"),
        ("attack-fixture-en/0530.png","English Giant Crab attack"),
        ("gold-integrated/4710.png","Gold Pit: English report"),
        ("gold-integrated/8430.png","Gold Pit: unchanged 360 XP"))
c=Image.new("RGB",(480,543),(13,20,29));d=ImageDraw.Draw(c)
for i,(f,caption) in enumerate(panels):
 p=Image.open(f);assert p.size==(240,160)
 x=i%2*240;y=i//2*181
 c.paste(p,(x,y));d.text((x+4,y+163),caption,"white")
c.save("gold-pit-campaign-checkpoint.png",optimize=True)
