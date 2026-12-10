#!/usr/bin/env python3
"""Replay from Desert Path to the Element Orb and test native Save/Continue."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('interactive','rom','battery','rtc_shim','output'):
        parser.add_argument(name,type=Path)
    parser.add_argument('--loss',action='store_true',help='Replay the native Humbaba defeat and return instead.')
    args=parser.parse_args()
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
        raise ValueError('This route requires the verified 128 KiB fixture.')
    lines=Path(__file__).with_name('cavern_loss_route.txt' if args.loss else 'cavern_route.txt').read_text().splitlines()
    e=[f'battery {args.battery.resolve()}']
    for line in lines:
        if line.startswith('tap '):
            e+=['run 7 8','run 125']*int(line.split()[1])
        else:
            e.append(line)
    run(e)
    if args.loss: return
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
