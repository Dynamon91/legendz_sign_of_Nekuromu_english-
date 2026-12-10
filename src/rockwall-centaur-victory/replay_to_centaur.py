#!/usr/bin/env python3
"""Replay ordinary inputs from the genuine Rockwall entrance to Centaur."""
from pathlib import Path
import subprocess
import sys
telemetry,rom,seed,folder=sys.argv[1:]
out=Path(folder);out.mkdir(parents=True,exist_ok=True)
events=[f'0:loadbattery:{seed}']
t=0
def move(n,k=None):
    global t
    if k is not None:events.append(f'{t}:p:{k}')
    t+=n
    if k is not None:events.append(f'{t}:r')
def tap(k=8,wait=125):move(7,k);move(wait)
def walk(k,frames=190,wait=120):move(frames,k);move(wait)
def grab(name):
    events.extend((f'{t}:s:{out/name}.png',f'{t}:save:{out/name}.state'))
def fight():
    for f in range(650,8000,125):
        events.extend((f'{t+f}:p:8',f'{t+f+7}:r'))
    move(8200)
move(375);move(15,3);move(260);move(15,3);move(185);move(8,8);move(412)
grab('cave-entry')
walk(6);walk(5);walk('5,7');grab('fight-one');fight()
walk('5,7');walk('5,6');walk('5,7');walk(5);grab('fight-two');fight()
walk('5,7',125);walk(5);walk('5,7');walk('5,6');walk(6);grab('fight-three');fight()
walk('5,6');walk(5);walk('5,7');walk(6,125,130);grab('centaur-field')
move(125);tap(3,180);tap(5,48);tap(8,180)
for _ in range(6):tap(8,150)
tap(0,180);tap(0,130);move(12,6);move(5);tap(8,155)
grab('centaur-ready')
subprocess.run([sys.executable,telemetry,rom,str(t+1),*events],check=True)
