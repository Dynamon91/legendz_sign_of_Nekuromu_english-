"""Install compact English labels for Soul Doll Details and trait tables."""
import argparse,hashlib,struct,string
from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter,ImageFont
BASE_HASH='f8d3bfcd1b8bc0b808bf208cbbe364613a4717ffa818889c2db94824ad647b3e'
ROM=0x08000000
POOL,LIMIT=0x17a8000,0x17a9000
C={c:0xa4+i for i,c in enumerate(string.ascii_uppercase)}
C.update({c:0x2d5+i for i,c in enumerate(string.ascii_lowercase+" !?.,'-&()+:/@")})
C[' ']=0
# Pointer, original string, native layout word, replacement label.
HEADS=(
 (0x631878,0x63121e,0x0e000008,'Aid'),
 (0x631880,0x631228,0x10000008,'Res.'),
 (0x631888,0x631232,0x1200000e,'Style'),
 (0x631890,0x631242,0x14000008,'Mood'),
 (0x631898,0x63124c,0x1600000a,'Bond'),
 (0x6318a0,0x631258,0x1800000e,'A-Quest'),
 (0x6318a8,0x631268,0x1a040004,'x'),
 (0x6318b0,0x63126e,0x1c00000c,'Moves'),
 (0x6318b8,0x63127c,0x26000008,'EX'),
)
RESIST=('None','Sleep','Paral.','Confus','Bind','Poison','Stone',
        'HitLock','MagLock','AidLock','E.Lock','Mind','Body','Seal','All')
TYPES=('Fight','Scout','Mixed','Power','Luck','Speed','Study',
       'Child','Cool','Mild','Quiet','Wild','Timid','Showy','Calm')
AID=(
 'None','Fire Up','Earth Up','Wind Up','Water Up','Light Up','Dark Up',
 'EarthDef','Wind Def','WaterDef','Fire Def','Dark Def','Core Def',
 'FireHeal','Earth HP','WindHeal','Water HP','Light HP','DarkHeal',
 'Magic Up','Atk Up','Speed Up','MDef Up','Def Up','Hit Up',
 'Mage','Striker','Runner','M.Ward','Guard','Brawler',
 'Mage Ace','Hit Ace','Spd Ace','Heal Ace','Def Ace','Atk Ace',
 'NoPoison','No Paral','NoConfus','No Sleep','No Seal','No Stone',
 'Swift','XP Up','MP Regen','ItemFind','Clean','Lure','Repel','Elem. Up',
)
def patch(src,fontpath):
    assert hashlib.sha256(src).hexdigest()==BASE_HASH
    assert src[POOL:LIMIT]==b'\xff'*(LIMIT-POOL)
    out=bytearray(src)
    cursor=POOL;allocated={}
    def change(slot,orig,label,limit):
        nonlocal cursor
        assert struct.unpack_from('<I',src,slot)[0]==ROM+orig,(hex(slot),hex(orig))
        assert 0<len(label)<=limit,label
        if label not in allocated:
            data=struct.pack(f'<{len(label)+1}H',*(C[c] for c in label),0xffff)
            assert cursor+len(data)<=LIMIT
            allocated[label]=cursor
            out[cursor:cursor+len(data)]=data
            cursor+=len(data)
        struct.pack_into('<I',out,slot,ROM+allocated[label])
    for slot,old,layout,label in HEADS:
        assert struct.unpack_from('<I',src,slot+4)[0]==layout
        cells=(layout&0xff)//2
        assert len(label)<=cells
        change(slot,old,label.ljust(cells),cells)
    for i,label in enumerate(RESIST+TYPES):
        slot=0xfcf8a0+4*i
        old=struct.unpack_from('<I',src,slot)[0]-ROM
        assert (0x631c00<=old<=0x631ca2) if i<len(RESIST) else (0x6313f2<=old<=0x63149a)
        change(slot,old,label,7 if i<len(RESIST) else 5)
    assert len(AID)==(0xfc6cdc-0xfc69bc)//16+1
    for i,label in enumerate(AID):
        slot=0xfc69bc+16*i
        old=struct.unpack_from('<I',src,slot)[0]-ROM
        assert 0x1d6d40<=old<=0x1d8b6a
        change(slot,old,label,8)
    # The Help popups are split into ten-cell lines before
    # tiles are rendered. Keep the special colon glyph (0xec).
    for slot,old,codes in (
       (0xfc6ce0,0x1d8b7c,tuple(C[c] for c in 'Aid')+(0xec,)+(0,)*6+tuple(C[c] for c in 'Elem. Up')),
       (0xfc6ce4,0x1d8ba2,tuple(C[c] for c in 'Elem Powerfills fast')),
       (0xfc6cb0,0x1d898c,tuple(C[c] for c in 'Aid')+(0xec,)+(0,)*6+tuple(C[c] for c in 'Clean')),
       (0xfc6cb4,0x1d89b2,tuple(C[c] for c in 'Doll stayscleaner.')),
    ):
        assert struct.unpack_from('<I',src,slot)[0]==ROM+old
        data=struct.pack(f'<{len(codes)+1}H',*codes,0xffff)
        assert cursor+len(data)<=LIMIT
        out[cursor:cursor+len(data)]=data
        struct.pack_into('<I',out,slot,ROM+cursor)
        cursor+=len(data)
    # The Japanese Help text occupies the first three columns of
    # each OAM row. Preserve the remaining columns of the R badge.
    mask=Image.new('L',(24,16))
    font=ImageFont.truetype(str(fontpath),9)
    l,t,w,b=font.getbbox('Help')
    assert w-l<=22 and b-t<=9
    ImageDraw.Draw(mask).text((1-l,5-t),'Help',255,font=font)
    mask=mask.point(lambda p:255 if p>=108 else 0)
    art=Image.new('L',mask.size)
    art.paste(14,(0,0,24,16),mask.filter(ImageFilter.MaxFilter(3)))
    art.paste(2,(0,0,24,16),mask)
    for i,offset in enumerate((0x61bf34,0x61bf54,0x61bf74,0x61bfd4,0x61bff4,0x61c014)):
        x=(i%3)*8;y=(i//3)*8
        pixels=art.crop((x,y,x+8,y+8)).tobytes()
        assert set(v for a in src[offset:offset+32] for v in (a&15,a>>4))<={0,2,14}
        out[offset:offset+32]=bytes(a|(b<<4) for a,b in zip(pixels[::2],pixels[1::2]))
    print(f'{len(HEADS)} headings, {len(RESIST)+len(TYPES)} traits, {len(AID)} short support labels')
    return out
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--font',required=True,type=Path)
    opt=p.parse_args()
    patched=patch(opt.source.read_bytes(),opt.font)
    with opt.output.open('xb') as f:f.write(patched)
