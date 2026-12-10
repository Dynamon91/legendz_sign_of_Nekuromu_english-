#!/usr/bin/env python3
"""Play the Chief → Mia → Triton → Volcanic Path checkpoint from a battery save."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

BOOT = '375 15:3 260 15:3 185 8:8 412'
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('interactive', 'rom', 'battery', 'rtc_shim', 'output'):
        parser.add_argument(name, type=Path)
    parser.add_argument('--entrance-only', action='store_true',
                        help='Save just beyond the gate before a random encounter.')
    args = parser.parse_args()
    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=True)
    env = os.environ | {'TZ':'UTC', 'QUEST_TEST_EPOCH':'1797111200',
                        'LD_PRELOAD':str(args.rtc_shim.resolve())}
    def replay(commands):
        result = subprocess.run([sys.executable, str(args.interactive.resolve()),
                                 str(args.rom.resolve())], input='\n'.join(commands+['quit'])+'\n',
                                text=True, cwd=out, env=env, capture_output=True, check=True)
        for line in result.stdout.splitlines():
            if not line.startswith('ok '):
                raise RuntimeError(line)
    def runs(spec):
        return ['run '+token.replace(':',' ') for token in spec.split()]
    def taps(n):
        return runs('7:8 125 '*n)
    commands = [f'battery {args.battery.resolve()}'] + runs(BOOT)
    def move(spec): commands.extend(runs(spec))
    def shot(name): commands.append(f'shot {name}.png')
    shot('chief-cold')
    move('120:7 100 70:7 125:5 190:7 125:5 100 160:4 140:7 190:6 190:6 190:4,6 170:4')
    move('190:4 200:4,6 190:6')
    commands.extend(taps(67))
    move('190:6 190:4,6 190:4 90:4,6 70:6 120:4 140')
    shot('marinova')
    move('190:4,6 120 190:4,6 120 125:4,6 5 7:8 180 7:8 125 53:6')
    move('70:6 65:6 160:4,6 130 63:5 70:6 155:4,6 140 40:4 190:4,6 130')
    move('34:7 190:4,6 135 75:4,7 190:4 130 165:4 120 190:6 120 58:7 195:4 120')
    move('190:4,6 120 149:4,6 5 7:8 175 97:4,6 7:8 170')
    shot('mia-welcome')
    for i in range(18):
        commands.extend(taps(1))
        if i in (0,8,9,11,15): shot(f'mia-{i}')
    move('175:5,7 5 7:8 155 190:5,7 120 190:5 120')
    move('190:5,7 120 190:5,7 120 190:5,7 120 200:7 180:5 190:5,7 190:5,7 190:5,7')
    commands.extend(taps(55))
    move('190:5,7 190:5,7 190:5,7 18:7 5 7:8 155 7:8 125')
    for i in range(10):
        commands.extend(taps(1))
        if i in (0,1,2): shot(f'triton-{i}')
    move('190:5,7 125')
    shot('gate-crossed')
    # Capture the actual on-screen arrival at 107 frames. The original controller
    # remains held for all 190 frames (including across this read-only capture).
    move('107:7')
    shot('banner')
    move('83:7 130')
    if not args.entrance_only:
        move('190:4,7 168:7 160:4,7 75:4 190:4,7 140:4')
        shot('random-encounter')
        for i in range(64):
            commands.extend(taps(1))
            if i in (10,15,25): shot(f'encounter-{i}')
        move('180:4,6 190:4 190:4,7 165:4,7 190:4 34:7 93:4 100')
    shot('destination')
    move('7:3 180 7:5 48 7:5 50 7:8 180 7:8 775')
    shot('saved')
    commands.append('savebattery native.sav')
    replay(commands)
    original = args.battery.read_bytes()
    native = (out/'native.sav').read_bytes()
    if len(original) != 0x20000 or len(native) != 0x10000:
        raise ValueError('This replay requires its known 128 KiB fixture and 64 KiB core export.')
    # The upper bank is carried over only for this known fixture, not a save converter.
    battery = out/'checkpoint.sav'
    battery.write_bytes(native + original[0x10000:])
    replay([f'battery {battery}'] + runs(BOOT) + ['shot reopened.png'])
    from PIL import Image, ImageChops
    if ImageChops.difference(Image.open(out/'destination.png'), Image.open(out/'reopened.png')).getbbox():
        print('Compare the destination and cold Continue captures; follower position/animation can differ.')

if __name__ == '__main__':
    main()
