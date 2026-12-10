#!/usr/bin/env python3
"""Check both battle tickers without conflating field encounter RNG."""
from pathlib import Path
import os,subprocess,sys
rom,scene,dest=sys.argv[1:]
out=Path(dest);out.mkdir()
ev=[f"0:load:{scene}"]
for f in range(40,4000,132):
    ev.extend((f"{f}:p:8",f"{f+7}:r"))
for f in range(30,3800,20):
    ev.append(f"{f}:s:{out/f'{f:04}.png'}")
    if f%100==50: ev.append(f"{f}:save:{out/f'{f:04}.state'}")
ev.append(f"4200:save:{out/'end.state'}")
env=os.environ|{"QUEST_TEST_EPOCH":"1797111200","LD_PRELOAD":str(Path("fixed_rtc.so").resolve()),"TZ":"UTC"}
subprocess.run([sys.executable,"telemetry.py",rom,"4210",*ev],env=env,check=True)
