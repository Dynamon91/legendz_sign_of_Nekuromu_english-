#!/usr/bin/env python3
"""Verify the Centaur Arrow hand-in and walk past Triton to Agadia."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('telemetry','rom','battery','rtc_shim','output'):
        p.add_argument(name,type=Path)
    p.add_argument('--before-mia',action='store_true',help='Test the road before showing Mia the Arrow.')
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
    def tap(key=8,wait=130):
        move(7,key);move(wait)
    def walk(k,frames=190,wait=120):
        move(frames,k);move(wait)
    move(375);move(15,3);move(260);move(15,3);move(185);move(8,8);move(412)
    grab('lighthouse')
    walk('5,6',155);grab('rigor-banner');move(125);walk(5)
    if a.before_mia:
        walk('5,6');walk(5)
        tap(8,150);grab('before-mia-guard')
        tap(8,155);grab('road-closed')
    else:
        walk(6);walk(6);walk('4,6');walk(4);walk('4,6')
        walk(4);walk('4,6');walk('4,6')
        move(125,'4,6');move(5);tap(8,180)
        grab('mia-start')
        for i in range(91):
            tap()
            if i in (0,1,2,47,48,66):grab(f'mia-{i}')
        move(175,'5,7');move(5);tap(8,155)
        walk('5,7');walk(5)
        for _ in range(3):walk('5,7')
        walk(5);move(62,'5,7');move(5);tap(8,155)
        grab('after-mia-guard');tap(8,155);grab('agadia-guard')
        for _ in range(4):tap(8,155)
        walk(5);grab('salamander')
        move(650)
        for _ in range(64):tap(8,125)
        grab('past-guard')
        walk(5);walk('5,7');walk('5,6');walk(4);grab('water-encounter')
        for f in range(650,8000,125):
            e.extend((f'{t+f}:p:8',f'{t+f+7}:r'))
        move(8200)
        walk(6);walk(5);move(190,7);walk(5);grab('agadia-banner');move(95)
        grab('agadia-field')
        move(150);tap(3,180);grab('agadia-menu')
        tap(5,48);tap(5,50);tap(8,180);grab('save-prompt')
        tap(8,775);grab('saved')
        e.append(f'{t}:battery:{a.output/"agadia.sav"}')
    subprocess.run([sys.executable,str(a.telemetry),str(a.rom),str(t+1),*e],env=env,check=True)
if __name__=='__main__':
    main()
