"""SkyEmu v4: cold Continue and open Auto-Quest; no quest is committed."""
def run(f,k=0):
    print("run",f,k)
def step(k,h,w):
    run(h,k);run(w)
run(375);step(1024,15,260);step(1024,15,185);step(1,8,435)
step(1024,5,155)
for _ in range(4): step(32,8,30)
step(1,8,145)
for i in range(9):
    step(1,5,150)
    print(f"shot cold-{i}.ppm")
print("ram linked.ram")
print("save end.sav")
