"""SkyEmu inputs for the fresh campaign starting from a completed Doll Reset."""
frames = {}
def push(f, key, hold=7):
    frames[f] = key
    frames[f+hold] = 0

push(375,1024,15);push(650,1024,15);push(850,32,8);push(980,1,8)
for f in range(1300,13970,155):
    push(f,1)
push(13990,1024)
for f in range(14170,18969,155):
    push(f,1)
for f,k in ((18990,64),(19020,1),(19350,1024),
            (21020,64),(21170,1),(21470,1024),
            (21730,1),(21980,1024),(22180,1),(22490,1)):
    push(f,k)
for f in range(22840,25175,180):
    push(f,1)
push(25225,1024)
for f in range(25375,28874,200):
    push(f,1)
shots={18960,20960,22430,23735,24275,25165,25550,25875,26550,27850,28850,28990}
previous=key=0
for f in sorted(set(frames)|shots):
    print("run", f-previous,key)
    if f in shots:
        print("shot",f"{f}.ppm")
        print("ram",f"{f}.ram")
        if f in (25165,28990):
            print("save",f"{f}.sav")
    previous=f
    key=frames.get(f,key)
