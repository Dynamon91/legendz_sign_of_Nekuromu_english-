"""SkyEmu controller commands for the blocked-save path."""
import subprocess
import sys
from pathlib import Path
src=Path(sys.argv[1])
lines=subprocess.check_output([sys.executable,str(src),"return"],text=True).splitlines()
for line in lines:
    print(line)
    if line=="shot return-55.ppm":
        break

def run(fr,key=0): print('run',fr,key)
def snap(stem): print('shot',stem+'.ppm')
def out(stem):
    print('save',stem+'.sav')
    print('ram',stem+'.ram')

out("notice")
run(65,1)              # Holding A must not approve both pages.
snap("held-confirm")
out("confirm")
run(20)
run(12,3)              # Ignore simultaneous A+B.
run(30)
snap("ignored-chord")
run(12,2)
run(30)
snap("back")
out("back")
run(12,1)
run(28)
snap("confirm-again")
run(15,1)              # Confirm restart after release.
run(360)
run(15,1024)
run(260)
snap("title")
run(15,1024)
run(185)
snap("continue-menu")
run(15,1)
run(520)
snap("loaded")
out("loaded")
