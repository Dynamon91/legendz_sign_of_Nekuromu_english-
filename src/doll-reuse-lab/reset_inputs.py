import sys
def run(fr,key=0): print('run',fr,key)
def shot(n): print('shot',f'reset-{n}.ppm')
events=[(375,1024,15),(650,1024,15),(850,32,6),(900,128,6),(980,1,8)]
events.extend((i,1,7) for i in [1450,1750,2025,2300,2600,2850,3220,3425,3630,3835,4040,4245,4450,4655,4860,5065])
if len(sys.argv)>1 and sys.argv[1]=="cancel":
    events=[e for e in events if e[0] < 4245]+[(4275,128,10),(4320,1,8),(4655,1,7)]
t=0
for f,k,h in events:
    run(f-t); shot(f)
    run(h,k); t=f+h
run(5750-t); shot(5750)
print('save reset.sav')
