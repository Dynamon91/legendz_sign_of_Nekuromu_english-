#!/usr/bin/env python3
"""Play through three Hellhounds and Chimera, then save at the Chief's house."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('telemetry','rom','battery','rtc_shim','output'):
        p.add_argument(name,type=Path)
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
    def still(frame,name):
        e.append(f'{frame}:s:{a.output/name}.png')
    def tap(key=8,wait=125):
        move(7,key);move(wait)
    move(375);move(15,3);move(260);move(15,3);move(185);move(8,8);move(412)
    grab('agadia-entrance')
    move(125,'4,6');move(120)
    for i,(n,k,wait) in enumerate(((14,'5,7',180),(61,6,175),(75,'4,7',175)),1):
        move(n,k);move(5);tap(8,wait)
        grab(f'hellhound-{i}-dialogue')
        if i==3:
            for f,name in ((3305,'attack'),(3365,'defense'),(3435,'magic'),(3485,'magic-defense'),(3545,'speed')):
                still(t+f,'stat-'+name)
        for _ in range(60):tap()
        grab(f'hellhound-{i}-cleared')
    move(190,'4,6');move(120);move(43,'4,7');move(5);tap(8,175)
    grab('chimera-dialogue')
    # Preserve the winning native 105-frame cadence; stop once the house is free.
    for f in range(12,7992,105):
        e.extend((f'{t+f}:p:8',f'{t+f+7}:r'))
    for f,name in ((3372,'chimera-battle'),(3867,'chimera-xp'),(3985,'after-battle'),
                   (4700,'village-rescued'),(5472,'chief'),(6500,'muspel-route')):
        still(t+f,name)
    move(7992);grab('chief-house')
    move(125);tap(8,175);tap(3,180);grab('chief-menu')
    tap(5,48);tap(5,50);tap(8,180);grab('save-prompt')
    tap(8,775);grab('saved')
    e.append(f'{t}:battery:{a.output/"chief-house.sav"}')
    subprocess.run([sys.executable,str(a.telemetry),str(a.rom),str(t+1),*e],env=env,check=True)
if __name__=='__main__':
    main()
