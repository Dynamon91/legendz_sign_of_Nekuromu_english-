#!/usr/bin/env python3
"""Replay the route from the native harbor save through Mia's audience."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('telemetry','rom','battery','rtc_shim','output'):
        p.add_argument(name,type=Path)
    p.add_argument('--lighthouse',action='store_true',help='Visit the optional lighthouse after leaving town.')
    a=p.parse_args()
    a.output.mkdir(parents=True,exist_ok=True)
    env=os.environ | {'TZ':'UTC','QUEST_TEST_EPOCH':'1797111200',
                      'LD_PRELOAD':str(a.rtc_shim.resolve())}
    e=[f'0:loadbattery:{a.battery.resolve()}']
    t=0
    def move(n,k=None):
        nonlocal t
        if k is not None:e.append(f'{t}:p:{k}')
        t+=n
        if k is not None:e.append(f'{t}:r')
    def grab(name):
        e.extend((f'{t}:s:{a.output/name}.png',f'{t}:save:{a.output/name}.state'))
    def tap(key=8,wait=125):
        move(7,key);move(wait)
    move(375);move(15,3);move(260);move(15,3);move(185);move(8,8);move(412)
    grab('harbor-resume')
    move(45,7);move(80,'4,7');move(70,4);move(190,'5,7');move(190,4);move(125)
    grab('market')
    move(165,4);move(120);move(190,6);move(120);move(58,7);move(195,4);move(120)
    move(190,'4,6');move(120);move(125,'4,6');move(24,'4,6');move(5)
    tap(8,175)
    for i in range(56):
        tap()
        if i in (7,9,13,31,45,54):grab(f'audience-{i}')
    for i in range(15):
        tap()
        if i in (2,3,6):grab(f'assignment-{i}')
    grab('temple-field')
    move(175,'5,7');move(5);tap(8,155)
    move(190,'5,7');move(120);move(190,5);move(120)
    for _ in range(3):
        move(190,'5,7');move(120)
    grab('coast')
    if a.lighthouse:
        move(190,'4,7');move(120);move(190,4);move(5);tap(8,160)
        grab('lighthouse-banner')
    else:
        move(190,'5,7');move(120);move(76,5);move(125,6);move(120)
        grab('cave-banner')
        move(220)
        grab('cave-field')
        tap(3,180);grab('cave-menu')
        tap(5,48);tap(5,50);tap(8,180);grab('save-prompt')
        tap(8,775);grab('cave-saved')
        e.append(f'{t}:battery:{a.output/"rockwall.sav"}')
    subprocess.run([sys.executable,str(a.telemetry),str(a.rom),str(t+1),*e],env=env,check=True)
if __name__=='__main__':
    main()
