"""Reproduce the native Earth follow-up on the cold Rockwall route."""
from pathlib import Path
import subprocess,sys
rom,seed,d=sys.argv[1:]
out=Path(d);out.mkdir(exist_ok=True)
e=[f'0:loadbattery:{seed}','375:p:3','390:r','650:p:3','665:r','850:p:8','858:r',
   '1270:p:6','1460:r','1580:p:5','1770:r','1890:p:7','2080:r']
for f in range(2320,7000,105):
 e.extend([f'{f}:p:8',f'{f+7}:r'])
for f in (3468,7190):e.append(f'{f}:s:{out/f"{f}.png"}')
subprocess.run([sys.executable,'telemetry.py',rom,'7300',*e],check=True)
