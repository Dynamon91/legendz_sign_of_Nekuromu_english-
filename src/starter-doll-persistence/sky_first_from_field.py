"""SkyEmu cross-core cold launch from the already-saved Middlesouth field."""
def run(fr,key=0): print('run',fr,key)
def step(fr,key,wait):
    run(fr,key)
    run(wait)
step(15,0,360)
step(15,1024,260)
step(15,1024,185)
step(15,1,430)
print('shot field.ppm')
step(5,1024,155)
for _ in range(4): step(8,32,30)
step(8,1,145)
for i in range(35):
    step(5,1,150)
    if i < 22 or i%3==0:
        print(f'shot first-{i:02}.ppm')
print('ram first.ram')
print('save first.sav')
