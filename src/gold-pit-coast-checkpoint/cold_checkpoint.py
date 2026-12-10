#!/usr/bin/env python3
"""Cold-open a newly exported campaign bank without stale emulator state."""
import os
from pathlib import Path
import subprocess
import sys

rom,first,path=sys.argv[1:]
out=Path(path); source=Path(first).read_bytes()
native=(out/"after-crab.sav").read_bytes()
assert len(source)==0x20000 and len(native) in (0x10000,0x20000)
assert native[:0x10000]!=source[:0x10000]
full=native if len(native)==0x20000 else native+source[0x10000:]
with (out/"campaign-copy.sav").open("xb") as f:f.write(full)
ev=[f"0:loadbattery:{out/'campaign-copy.sav'}","375:p:3","390:r",
    "650:p:3","665:r","850:p:8","858:r",
    f"1270:s:{out/'cold-field.png'}",f"1270:save:{out/'cold-field.state'}",
    "1460:p:3","1468:r",f"1630:s:{out/'cold-command.png'}",
    f"1630:save:{out/'cold-command.state'}",f"1690:battery:{out/'cold-readback.sav'}"]
env=os.environ|{"QUEST_TEST_EPOCH":"1797111300","TZ":"UTC",
                "LD_PRELOAD":str(Path("fixed_rtc.so").resolve())}
subprocess.run([sys.executable,"telemetry.py",rom,"1700",*ev],env=env,check=True)
readback=(out/"cold-readback.sav").read_bytes()
assert readback==full[:len(readback)]
