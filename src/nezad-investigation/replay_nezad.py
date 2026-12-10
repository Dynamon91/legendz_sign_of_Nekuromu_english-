#!/usr/bin/env python3
"""Replay native Volcanic Path to Nezad using desktop mGBA."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('interactive','rom','battery','rtc_shim','output'):
        parser.add_argument(name,type=Path)
    parser.add_argument('--elder-state', type=Path,
                        help='Optional replay from the captured n9 state just before talking to the Elder.')
    args = parser.parse_args()
    output=args.output.resolve()
    output.mkdir(parents=True,exist_ok=True)
    env=os.environ | {'TZ':'UTC','QUEST_TEST_EPOCH':'1797111200',
                      'LD_PRELOAD':str(args.rtc_shim.resolve())}
    def run(commands):
        result=subprocess.run([sys.executable,str(args.interactive.resolve()),
                               str(args.rom.resolve())],input='\n'.join(commands+['quit'])+'\n',
                              capture_output=True,text=True,cwd=output,env=env,check=True)
        for line in result.stdout.splitlines():
            if not line.startswith('ok '):
                raise RuntimeError(line)
    fixture=args.battery.read_bytes()
    if len(fixture)!=0x20000:
        raise ValueError('This fixture must be the verified 128 KiB checkpoint.')
    lines=Path(__file__).with_name('nezad_route.txt').read_text().splitlines()
    e=[f'battery {args.battery.resolve()}']
    if args.elder_state:
        e.extend(['run 10',f'load {args.elder_state.resolve()}'])
        lines=lines[lines.index("shot villager.png")-2:]
    for line in lines:
        if line.startswith('tap '):
            e+=['run 7 8','run 125']*int(line.split()[1])
        elif line.startswith(('shot ','savebattery ')):
            e.append(line)
        else:
            e.append('run '+line.replace(':',' '))
    run(e)
    lower=(output/'result.sav').read_bytes()
    if len(lower)!=0x10000:
        raise ValueError('Expected native 64 KiB core export.')
    battery=output/'checkpoint.sav'
    battery.write_bytes(lower+fixture[0x10000:])
    run([f'battery {battery}','run 375','run 15 3','run 260','run 15 3',
         'run 185','run 8 8','run 412','shot reopened.png','run 7 3',
         'run 185','shot location.png'])

if __name__=='__main__':
    main()
