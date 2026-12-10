#!/usr/bin/env python3
"""Replay three native coastal routes from copies of one Middlesouth battery."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ('telemetry','rom','battery','rtc_shim','output'):
        p.add_argument(name, type=Path)
    p.add_argument('route', choices=('shrine','prairies','seaside','reopen'))
    args = p.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    env = os.environ | {'TZ':'UTC','LD_PRELOAD':str(args.rtc_shim.resolve()),
        'QUEST_TEST_EPOCH': '1797111200' if args.route in ('seaside','reopen') else '1796934570'}
    e = [f'0:loadbattery:{args.battery.resolve()}']
    def press(frame, key, hold):
        e.extend((f'{frame}:p:{key}', f'{frame+hold}:r'))
    def grab(frame, name):
        e.extend((f'{frame}:s:{args.output/name}.png',f'{frame}:save:{args.output/name}.state'))
    press(375,3,15)
    press(650,3,15)
    press(850,8,8)
    if args.route == 'shrine':
        press(1270,'4,7',190)
        press(1460,4,315)
        grab(1775,'shrine')
        last=1777
    elif args.route == 'prairies':
        for frame,key in ((1270,6),(1460,'5,6'),(1650,5),(1840,7)):
            press(frame,key,190)
        grab(2030,'prairies')
        last=2032
    elif args.route == 'reopen':
        grab(1270,'reopen')
        last=1272
    else:
        for start,end,key in ((1300,1560,7),(1580,1760,5),(1780,2120,6),
                             (2140,2300,4),(2320,2560,7),(2700,2950,6),
                             (2970,3150,4),(3200,3340,7),(3350,3500,5)):
            press(start,key,end-start)
        grab(2270,'seaside')
        grab(3500,'wisp')
        for f in range(4150,9958,132):
            press(f,8,7)
        if os.environ.get('BATTLE_FRAMES'):
            for f in range(5000,6901,40):
                e.append(f'{f}:s:{args.output}/battle-{f}.png')
        grab(9958,'cave')
        for f,k in ((9978,3),(10140,5),(10195,5),(10252,8),(10439,8),(10636,8),(11208,8)):
            press(f,k,7)
        grab(11208,'saved')
        e.append(f'11415:battery:{args.output/"seaside.sav"}')
        grab(11415,'save-menu')
        last=11416
    subprocess.run([sys.executable,str(args.telemetry),str(args.rom),str(last),*e],
                   env=env,check=True)
if __name__ == '__main__':
    main()
