"""Translate support descriptions displayed by the battle Help resolver."""
import argparse,hashlib,struct
from pathlib import Path
from traits_labels import C
BASE_HASH='b071ddd0ad175094acd36ae7cf111b72966cf6930806f41634f86c1e66ee06d1'
ROM=0x08000000
FIRST=0xfc69bc
POOL,LIMIT=0x17aa800,0x17ac800
C={**C,'+':0xd7,'-':0xd8,'%':0xd6}
C.update({str(i):0xc9+i for i in range(10)})
LINES=[('No stat changes.',)]
for elem in ('Fire','Earth','Wind','Water','Light','Dark'):
    LINES.append((f'{elem} bonus effects','have double power.'))
for elem in ('Earth','Wind','Water','Fire','Dark','core elements'):
    LINES.append((f'Take 10% less {elem}', 'damage from foes.') if elem!='core elements'
                 else ('Take 10% less damage','from 4 core elements'))
for elem in ('Fire','Earth','Wind','Water','Light','Dark'):
    LINES.append(('Heal HP each turn in',f'terrain with {elem}.'))
LINES += [
 ('Magic rises by 25.',),('Attack rises by 25.',),('Speed rises by 25.',),
 ('Magic Defense +25.',),('Defense rises by 25.',),
 ('Attack and Magic +25','Def and MDef -25.'),
 ('Magic rises by 50.','Defense falls by 25.'),
 ('Attack rises by 50.','Magic Defense -25.'),
 ('Speed rises by 50.','Magic falls by 25.'),
 ('Magic Defense +50.','Attack falls by 25.'),
 ('Defense rises by 50.','Speed falls by 25.'),
 ('Attack and Magic +50','Def and MDef -50.'),
 ('Magic move accuracy','rises by 10%.'),
 ('Strike move accuracy','rises by 10%.'),
 ('Lets you strike','first in battle.'),
 ('Healing moves are','20% more effective.'),
 ('Guard move success','rate rises by 10%.'),
 ('Move critical rate','rises by 10%.'),
 ('Gives resistance','to poison.'),
 ('Gives resistance','to paralysis.'),
 ('Gives resistance','to confusion.'),
 ('Gives resistance','to sleep.'),
 ('Gives resistance','to seals.'),
 ('Gives resistance','to petrification.'),
 ('Walk faster','in the field.'),
 ('Earn 20% more XP','for winning battles.'),
 ('Restore a little','Saga MP as you walk.'),
 ('More item drops','after battle wins.'),
 ('Dolls get dirty','less easily.'),
 ('Slightly more enemy','while traveling.'),
 ('Slightly fewer enemy','while traveling.'),
 ('Element Power fills','faster in battle.'),
]
SHORT={
 35:('Guard move','success','rate +10%'),
 44:('XP +20%','after wins'),
}
def enc(s):
    return tuple(C[c] for c in s)
def patch(src):
    assert hashlib.sha256(src).hexdigest()==BASE_HASH
    assert len(LINES)==51
    assert src[POOL:LIMIT]==b'\xff'*(LIMIT-POOL)
    r=bytearray(src)
    cur=POOL
    def write(slot,lines,width,maxrows,low,high):
        nonlocal cur
        old=struct.unpack_from('<I',src,slot)[0]-ROM
        assert low<=old<=high,(hex(slot),hex(old))
        assert 1<=len(lines)<=maxrows and all(0<len(t)<=width for t in lines),(hex(slot),lines)
        cells=tuple(c for i,t in enumerate(lines) for c in enc(t.ljust(width) if i<len(lines)-1 else t))+(0xffff,)
        data=struct.pack(f'<{len(cells)}H',*cells)
        assert cur+len(data)<=LIMIT
        struct.pack_into('<I',r,slot,ROM+cur)
        r[cur:cur+len(data)]=data
        cur+=len(data)
    for i,lines in enumerate(LINES):
        p=FIRST+i*16
        write(p+12,lines,20,2,0x1d6dae,0x1d8bc8)
        if i in SHORT:
            write(p+8,SHORT[i],10,3,0x17a9000,0x17aa800)
    return r
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    opt=p.parse_args()
    patched=patch(opt.source.read_bytes())
    with opt.output.open('xb') as f:f.write(patched)
