"""Controller input for battery-only Continue from operation-boundary cuts."""
def run(fr,key=0): print('run',fr,key)
def step(fr,key,wait):
    run(fr,key)
    run(wait)
step(15,0,360)
step(15,1024,260)
step(15,1024,185)
step(15,1,430)
print('shot continue.ppm')
print('ram continue.ram')
print('save reopened.sav')
