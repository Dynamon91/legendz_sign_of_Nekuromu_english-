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

def step(frames,key):
    global t
    push(t,key,frames)
    t+=frames+12
t=base+1280
for frames,key in ((55,5),(48,6),(55,5),(140,5),(85,4),(150,6),(185,5)):
    step(frames,key)
capture(t,"crab-start")
t+=1050
for i in range(84):
    push(t,8)
    if i%5==1: capture(t+117,f"fight-{i:02}")
    t+=132
capture(t+10,"crab-after")
push(t+25,3)
capture(t+160,"command")
push(t+190,5); push(t+247,5)
capture(t+297,"save-selected")
push(t+305,8)
capture(t+530,"save-prompt")
push(t+625,8)
capture(t+900,"save-done")
push(t+990,8)
battery(t+1220,"after-crab")
capture(t+1220,"saved-field")
env=os.environ | {"QUEST_TEST_EPOCH":"1797111200","LD_PRELOAD":str(Path("fixed_rtc.so").resolve()),"TZ":"UTC"}
subprocess.run([sys.executable,"telemetry.py",rom,str(t+1230),*events],env=env,check=True)
