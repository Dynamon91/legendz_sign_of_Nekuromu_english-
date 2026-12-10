#!/usr/bin/env python3
"""Compare the chest box and inventory from a genuine pre-chest mGBA state."""
from pathlib import Path
import subprocess
import sys
telemetry,rom,seed,folder=sys.argv[1:]
out=Path(folder);out.mkdir(parents=True,exist_ok=True)
events=[f'0:load:{seed}']
def tap(n,k,d=7):events.extend([f'{n}:p:{k}',f'{n+d}:r'])
def grab(n,label):
    events.extend([f'{n}:s:{out/label}.png',f'{n}:save:{out/label}.state'])
tap(0,5,24);tap(29,8);grab(196,'reward')
tap(386,8);grab(548,'open')
tap(673,3);tap(860,5);tap(915,8);grab(1102,'inventory')
tap(1150,0);tap(1370,0);grab(1570,'after-close')
tap(1640,3);grab(1830,'commands')
tap(1840,5);tap(1900,5);tap(1960,8);grab(2150,'prompt')
tap(2160,8);grab(2942,'saved')
events.append(f'2960:battery:{out/"after-chest.sav"}')
subprocess.run([sys.executable,telemetry,rom,'2962',*events],check=True)
