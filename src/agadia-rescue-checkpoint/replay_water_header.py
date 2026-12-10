#!/usr/bin/env python3
"""Replay ordinary inputs from the native post-Hellhound Agadia state."""
from argparse import ArgumentParser
from pathlib import Path
import subprocess
import sys
from PIL import Image,ImageChops


def main():
    p=ArgumentParser(description=__doc__)
    for n in ('interactive','base','patched','agadia_cleared_state','out'):
        p.add_argument(n,type=Path)
    a=p.parse_args()
    o=a.out.resolve();o.mkdir(exist_ok=True,parents=True)
    for name,rom in (('before',a.base),('after',a.patched)):
        c=[f'load {a.agadia_cleared_state.resolve()}','run 190 4,7','run 230 5',
           'run 120','run 230 4']
        for t in range(1,18):
            c.extend((f'run 40 {4 if t%2 else 5}',f'shot {o/name}-{t}.png'))
        c.append('quit')
        q=subprocess.run([sys.executable,str(a.interactive),str(rom),'water-header-qa'],
                         input='\n'.join(c)+'\n',text=True,capture_output=True,check=True)
        assert all(ln.startswith('ok ') for ln in q.stdout.splitlines()),q.stdout
    diffs=[]
    for t in range(1,18):
        with Image.open(o/f'before-{t}.png') as x,Image.open(o/f'after-{t}.png') as y:
            if d:=ImageChops.difference(x,y).getbbox(): diffs.append((t,d))
    assert diffs==[(14,(0,24,43,45)),(15,(0,24,43,45))],diffs
    print('Matched natural water battle: 2 header frames, no differences outside Japanese subtitle pixels.')
if __name__=='__main__':main()
