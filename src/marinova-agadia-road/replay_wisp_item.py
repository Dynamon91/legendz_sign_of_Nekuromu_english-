#!/usr/bin/env python3
"""Replay the natural Spirit Dew battle test or inspect its item Help."""
from argparse import ArgumentParser
from pathlib import Path
import subprocess
import sys
a=ArgumentParser(description=__doc__)
for name in ('telemetry','rom','battery','output'):
    a.add_argument(name,type=Path)
a.add_argument('--help-box',action='store_true')
p=a.parse_args()
p.output.mkdir(parents=True,exist_ok=True)
events=[f'0:loadbattery:{p.battery}','375:p:3','390:r','650:p:3','665:r','850:p:8','858:r',
        '1300:p:7','1560:r','1580:p:5','1760:r','1780:p:6','2120:r','2140:p:4','2300:r',
        '2320:p:7','2560:r','2700:p:6','2950:r','2970:p:4','3150:r','3200:p:7','3340:r',
        '3350:p:5','3500:r','4010:p:5','4019:r','4110:p:8','4121:r']
def grab(f,n):events.append(f'{f}:s:{p.output/n}.png')
grab(4285,'items')
if p.help_box:
    events.extend(('4300:p:11','4307:r'))
    grab(4475,'spirit-dew-help')
    events.extend(('4500:p:0','4507:r','4620:p:7','4627:r','4700:p:11','4707:r'))
    grab(4860,'antidote-help')
    end=5000
else:
    events.extend(('4460:p:8','4469:r','4690:p:8','4700:r','5700:p:5','5708:r','5800:p:8','5807:r'))
    for f,n in ((4560,'used'),(4890,'heal-before'),(4900,'heal'),(4910,'heal-after'),(5920,'after-use')):
        grab(f,n)
    end=6125
subprocess.run([sys.executable,str(p.telemetry),str(p.rom),str(end),*events],check=True)
