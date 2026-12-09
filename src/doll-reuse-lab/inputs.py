"""Desktop SkyEmu lab controller replay. A=1, Right=128, Down=32, Start=1024."""
import sys
def run(fr,key=0): print('run',fr,key)
def step(fr,key,wait):
    run(fr,key)
    run(wait)
def snap(stem): print('shot',stem+'.ppm')
def output(stem): 
    print('save',stem+'.sav')
    print('ram',stem+'.ram')

step(15,0,360)
step(15,1024,260)
step(15,1024,185)
step(15,1,430)
snap('field')
step(5,1024,155)
for _ in range(4): step(8,32,30)
step(8,1,145)
snap('menu')
if sys.argv[1] == 'before':
    print('ram before.ram')
elif sys.argv[1] == 'return':
    for i in range(68):
        step(5,1,160 if i<7 else 150)
        snap(f'return-{i:02}')
    run(180)
    output('returned')
else:
    for i in range(18):
        step(5,1,145)
        snap(f'cold-{i:02}')
        print('ram',f'cold-{i:02}.ram')
    output('cold')
