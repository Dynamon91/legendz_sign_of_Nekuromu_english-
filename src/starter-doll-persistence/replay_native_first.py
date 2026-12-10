#!/usr/bin/env python3
"""Replay Reborn-to-first-quest in ONE process, preserving the real battery."""
import os
from pathlib import Path
import subprocess
import sys

rom, seed, directory = sys.argv[1:]
out = Path(directory)
out.mkdir()
events = [f"0:loadbattery:{seed}"]
def push(frame, key, hold=7):
    events.extend((f"{frame}:p:{key}", f"{frame+hold}:r"))
def capture(frame, name):
    events.extend((f"{frame}:s:{out/name}.png", f"{frame}:save:{out/name}.state"))
def battery(frame, name):
    events.append(f"{frame}:battery:{out/name}.sav")

push(375,3,15)
push(650,3,15)
push(850,8,8)
for f in range(1300,3501,155):
    push(f,8)
capture(1730,"ally-continued")
base = 3890
for duration in (5220,12580,12580):
    for f in range(100,duration-180,160):
        push(base+f,8)
    base += duration
for f in range(100,5221,160):
    push(base+f,8)
base += 5355
capture(base+1270,"field")
push(base+1295,3,5)
for f in (1455,1493,1531,1569):
    push(base+f,5,5)
push(base+1607,8,5)
for f in range(1760,6201,155):
    push(base+f,8,5)
    capture(base+f+120,f"{f}")
    if f in (2225,2380,2535,3000,3310,3465,4550):
        battery(base+f+123,f"{f}")
battery(base+6345,"end")
capture(base+6345,"end")
env=os.environ | {"QUEST_TEST_EPOCH":"1797111200","LD_PRELOAD":str(Path("fixed_rtc.so").resolve()),"TZ":"UTC"}
subprocess.run([sys.executable,"telemetry.py",rom,str(base+6350),*events],env=env,check=True)
