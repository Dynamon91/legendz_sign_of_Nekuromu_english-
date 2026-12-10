#!/usr/bin/env python3
"""Replay the same hatch with two B presses, changing Ally's name to Al."""
from pathlib import Path
import subprocess
import sys

r=subprocess.run([sys.executable,str(Path(sys.argv[1]))],capture_output=True,check=True)
lines=r.stdout.decode().splitlines()
frame=0
changed=False
for line in lines:
    cmd,*parts=line.split()
    if cmd=="run":
        d,k=map(int,parts)
        if frame==25165 and d==60 and k==0:
            changed=True
            print("run 8 0\nrun 7 2\nrun 14 0\nrun 7 2\nrun 24 0")
        else:
            print(line)
        frame+=d
    else:
        print(line)
assert frame==28990 and changed
