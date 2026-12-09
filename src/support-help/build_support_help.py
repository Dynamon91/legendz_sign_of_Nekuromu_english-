"""Translate the Soul Doll Details support Help bank without changing effect logic."""
import argparse,hashlib,struct
from pathlib import Path
from traits_labels import C, AID
BASE_HASH='892973d1cf3d4b70871317e7fb6615657972f8a0def9e656d73ea0c1dc025a94'
ROM=0x08000000
POOL,LIMIT=0x17a9000,0x17aa800
FIRST=0xfc69bc
# The shipped menu uses native percentage and up/down glyphs.
C={**C,'+':0xd7,'-':0xd8,'%':0xd6,'x':C['x']}
C.update({str(i):0xc9+i for i in range(10)})
LINES=[None]
for element in ('Fire','Earth','Wind','Water','Light','Dark'):
    LINES.append((f'{element} elem','bonus: 2x','power'))
for element in ('Earth','Wind','Water','Fire','Dark','Core'):
    LINES.append((f'{element} dmg','taken is','10% lower') if element!='Core' else ('Core elems','10% less','dmg taken'))
for element in ('Fire','Earth','Wind','Water','Light','Dark'):
    LINES.append((f'{element} zone','Heals HP','each turn'))
LINES += [
 ('Magic +25',),('Atk +25',),('Speed +25',),('MDef +25',),('Def +25',),
 ('Atk/Mag+25','Def/MDef','-25'),('Magic +50','Def -25'),('Atk +50','MDef -25'),
 ('Speed +50','Magic -25'),('MDef +50','Atk -25'),('Def +50','Speed -25'),
 ('Atk/Mag+50','Def/MDef','-50'),('Magic hit','rate +10%'),('Strike hit','rate +10%'),
 ('Strikes','first'),('Healing at','120% power'),('Guard move','and spell','hit +10%'),
 ('Crit rate','+10%'),('Resists','poison'),('Resists','paralysis'),('Resists','confusion'),
 ('Resists','sleep'),('Resists','seals'),('Resists','stone'),('Walk','faster'),
 ('Slightly','more XP','for wins'),('Regain MP','while','walking'),('More item','drops on','a win'),
 None,('Slightly','more wild','encounters'),('Slightly','fewer wild','encounters'),None,
]
RENAME={24:'Offense+',30:'All-Out'}
def words(vals):
    return struct.pack(f'<{len(vals)}H',*vals)
def enc(s):
    return tuple(C[c] for c in s)
def patch(src):
    assert hashlib.sha256(src).hexdigest()==BASE_HASH
    assert len(LINES)==len(AID)==51
    assert src[POOL:LIMIT]==b'\xff'*(LIMIT-POOL)
    out=bytearray(src)
    cur=POOL
    def put(slot,data):
        nonlocal cur
        assert cur+len(data)<=LIMIT
        struct.pack_into('<I',out,slot,ROM+cur)
        out[cur:cur+len(data)]=data
        cur+=len(data)
    for i,lines in enumerate(LINES):
        if lines is None:continue
        pos=FIRST+16*i
        name,head,body,long=struct.unpack_from('<4I',src,pos)
        assert 0x097a8000<=name<0x097a9000
        assert 0x081d6d40<=head<body<long<=0x081d8c02
        assert 1<=len(lines)<=3
        assert all(1<=len(line)<=10 for line in lines),(i,lines)
        label=RENAME.get(i,AID[i])
        if i in RENAME:
            assert len(label)<=8
            put(pos,words(enc(label)+(0xffff,)))
        # Retain the native heading control glyph and fixed ten-cell split.
        h=enc('Aid')+(0xec,)+(0,)*6+enc(label)+(0xffff,)
        put(pos+4,words(h))
        b=tuple(v for k,line in enumerate(lines) for v in enc(line if k==len(lines)-1 else line.ljust(10)))+(0xffff,)
        put(pos+8,words(b))
        assert struct.unpack_from('<I',out,pos+12)[0]==long
    print(f'{sum(bool(x) for x in LINES)} additional Help descriptions, two existing retained')
    return out
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    opt=p.parse_args()
    patched=patch(opt.source.read_bytes())
    with opt.output.open('xb') as f:f.write(patched)
