#!/usr/bin/env python3
"""Replay the native ferry route from the Seaside Path campaign battery."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('telemetry','rom','battery','rtc_shim','output'):
        p.add_argument(name,type=Path)
    p.add_argument('--no',action='store_true',help='Decline at the ferry instead of leaving.')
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
    move(375);move(15,3);move(260)
    move(15,3);move(185);move(8,8);move(412)
    grab('seaside-continued')
    move(190,6);move(190,5)
    move(60,6);move(5,4);move(15,6);move(5,4);move(15,6)
    move(130);move(125);move(150,'5,6');move(125,'5,7');move(190)
    grab('lower-cave')
    move(125,5);move(120)
    grab('cave-wisp')
    for f in range(650,7000,125):
        e.extend((f'{t+f}:p:8',f'{t+f+7}:r'))
    move(7200)
    grab('cave-cleared')
    move(125,5);move(255)
    move(165,5);move(140)
    move(190,6);move(130)
    move(190,6);move(130)
    grab('village-banner')
    move(125);move(160,'4,6')
    move(20,4);move(5);tap(8,75)
    move(80,4)
    move(15,6);move(5);tap(8,155)
    grab('feel')
    for _ in range(24):tap()
    move(125,'4,6');move(130)
    move(22,'4,6');move(5);tap(8,160)
    tap(8,140);tap(8,140)
    for i in range(53):
        tap()
        if i in (0,38,45):grab(f'leila-{i}')
    move(140,'5,7');move(122)
    move(170,5);move(95,6)
    move(23,'5,6');move(5);tap(8,150)
    grab('ferry')
    tap(8,160);tap(6,15);tap(8,160)
    if a.no:
        tap(8,170);grab('ferry-declined')
        tap(8,150);grab('still-at-dock')
    else:
        tap(6,30);grab('ferry-yes-cursor')
        tap(8,170);grab('ferry-accepted')
        tap();move(780)
        grab('harbor-banner')
        move(270);move(125)
        for i in range(8):
            tap()
            if i in (0,5):grab(f'harbor-{i}')
        grab('harbor-field')
        move(190);tap(3,155);move(220);tap(3,180)
        grab('harbor-menu')
        tap(5,48);tap(5,50);tap(8,180)
        grab('save-prompt')
        tap(8,775);grab('game-saved')
        e.append(f'{t}:battery:{a.output/"harbor.sav"}')
    subprocess.run([sys.executable,str(a.telemetry),str(a.rom),str(t+1),*e],env=env,check=True)
if __name__=='__main__':
    main()
