from pathlib import Path
events={0:0,375:1024,390:0,650:1024,665:0,850:1,858:0}
for f in range(1300,15001,155):
    events[f]=1; events[f+5]=0
    if f<11500: events[f+135]=-1
frame=0; key=0
for f,v in sorted(events.items()):
    if f>frame: print("run",f-frame,key)
    frame=f
    if v<0:
        print("shot",f"{f-135}.ppm")
        if f>8000:print("ram",f"{f-135}.ram")
    else: key=v
print("run",15320-frame,key)
print("save end.sav")
