#!/usr/bin/env python3
"""Compare the native Chimera reward and house save from the same real boss state."""
from pathlib import Path
import subprocess
import sys
telemetry,rom,seed,anchor,folder=sys.argv[1:]
out=Path(folder); out.mkdir(parents=True,exist_ok=True)
events=[f'0:loadbattery:{seed}',f'0:load:{anchor}']
for f in range(12,7992,105):
    events.extend([f'{f}:p:8',f'{f+7}:r'])
for f,label in [(3867,'xp'),(3985,'fire-crystal'),(6500,'volcano')]:
    events.append(f'{f}:s:{out/label}.png')
t=7992
def move(n,k=None):
    global t
    if k is not None:events.append(f'{t}:p:{k}')
    t+=n
    if k is not None:events.append(f'{t}:r')
def tap(k=8,wait=125):move(7,k);move(wait)
def grab(name):
    events.extend((f'{t}:s:{out/name}.png',f'{t}:save:{out/name}.state'))
move(125);tap(8,175);grab('house')
tap(3,180);grab('commands')
tap(5,48);tap(5,50);tap(8,180);grab('save-choice')
tap(8,775);grab('saved')
events.append(f'{t}:battery:{out/"chief-house.sav"}')
subprocess.run([sys.executable,telemetry,rom,str(t+1),*events],check=True)
