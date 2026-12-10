#!/usr/bin/env python3
"""Replay the route past Desert Path and into the native Dwarf's Mine."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('interactive','rom','battery','rtc_shim','output'):
        parser.add_argument(name,type=Path)
    parser.add_argument('--reopen',type=Path,help='Only cold Continue the verified mine battery.')
    parser.add_argument('--east-state',type=Path,help='Pair the native world arrival from its approach state.')
    parser.add_argument('--mine-state',type=Path,help='Pair the native mine arrival from its approach state.')
    parser.add_argument('--entrance',action='store_true',help='Use the adjusted continuous route verified on the final ROM.')
    a=parser.parse_args()
    o=a.output.resolve()
    o.mkdir(parents=True,exist_ok=True)
    env=os.environ | {'TZ':'UTC','QUEST_TEST_EPOCH':'1797111200',
                      'LD_PRELOAD':str(a.rtc_shim.resolve())}
    def run(commands):
        result=subprocess.run([sys.executable,str(a.interactive.resolve()),
                               str(a.rom.resolve())],input='\n'.join(commands+['quit'])+'\n',
                              capture_output=True,text=True,cwd=o,env=env,check=True)
        for line in result.stdout.splitlines():
            if not line.startswith('ok '):
                raise RuntimeError(line)
    fixture=a.battery.read_bytes()
    if len(fixture)!=0x20000:
        raise ValueError('This route requires the verified 128 KiB fixture.')
    def reopen(bat):
        run([f'battery {bat.resolve()}','run 375','run 15 3','run 260','run 15 3',
             'run 185','run 8 8','run 412','shot reopened.png','run 7 3',
             'run 185','shot location.png'])
    if a.reopen:
        reopen(a.reopen)
    elif a.east_state or a.mine_state:
        e=[f'battery {a.battery.resolve()}','run 10']
        if a.east_state:
            e.extend([f'load {a.east_state.resolve()}','run 220 5,7','shot east.png'])
        if a.mine_state:
            e.extend([f'load {a.mine_state.resolve()}','run 125 7','shot arrival.png'])
        run(e)
    else:
        tape=Path(__file__).with_name('mine_entrance_route.txt' if a.entrance else 'mine_route.txt').read_text().splitlines()
        run([f'battery {a.battery.resolve()}']+tape)
        lower=(o/'result.sav').read_bytes()
        if len(lower)!=0x10000:
            raise ValueError('Expected native 64 KiB core export.')
        bat=o/'checkpoint.sav'
        bat.write_bytes(lower+fixture[0x10000:])
        reopen(bat)
if __name__=='__main__':
    main()
