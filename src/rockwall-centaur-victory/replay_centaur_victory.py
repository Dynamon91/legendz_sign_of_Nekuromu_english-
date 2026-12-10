#!/usr/bin/env python3
"""Replay the Centaur win, proof award, and native Lighthouse Save."""
from pathlib import Path
import subprocess
import sys
telemetry,rom,seed,anchor,folder=sys.argv[1:]
out=Path(folder); out.mkdir(parents=True,exist_ok=True)
events=[f'0:loadbattery:{seed}',f'0:load:{anchor}']
for f in range(12,11950,105):
    events.extend([f'{f}:p:8',f'{f+7}:r'])
for f,label in [(7175,'xp'),(8275,'proof'),(9540,'odo'),(10512,'training')]:
    events.append(f'{f}:s:{out/label}.png')
t=11950
def move(n,k=None):
    global t
    if k is not None:events.append(f'{t}:p:{k}')
    t+=n
    if k is not None:events.append(f'{t}:r')
def tap(k=8,wait=125):move(7,k);move(wait)
def grab(name):
    events.extend((f'{t}:s:{out/name}.png',f'{t}:save:{out/name}.state'))
move(125);tap(8,165);tap(8,160);tap(8,160)
for _ in range(15):tap()
tap(7,50);tap(8,155)
tap(8,155);tap(8,155)
for _ in range(7):tap()
tap(6,35);tap(8,160);grab('shu-chosen')
for _ in range(7):tap(8,175)
move(305);tap(3,180);grab('lighthouse-menu')
tap(5,48);tap(8,175);grab('loot')
tap(7,175);tap(5,48);tap(5,48);grab('proof-item')
tap(0,180);tap(0,180);tap(3,180)
tap(5,48);tap(5,50);tap(8,180);grab('save-prompt')
tap(8,775);grab('saved')
events.append(f'{t}:battery:{out/"lighthouse.sav"}')
subprocess.run([sys.executable,telemetry,rom,str(t+1),*events],check=True)
