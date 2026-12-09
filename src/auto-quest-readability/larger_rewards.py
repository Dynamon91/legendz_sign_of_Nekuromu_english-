"""Install a larger, high-contrast typeface for Auto-Quest results only."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from, pack
from PIL import Image, ImageDraw, ImageFont, ImageFilter

GOOD_HASHES={
 '71eed21000b3a35be206a9bf075881ad04de7fec8bcea6dd97978e294b57b12c',
 '005ddf5ca236789f7879de3595e6bc8549d0d778bd4ca48ca5f241869a23ae2f',
}
ROM=0x8000000
ATLAS=0x1e00000
START=0x9000
LIMIT=0x9800
POOL=0x18b0000
TABLES={0:(0x1706800,0x18b4000,20,64,0xf77d4),
        3:(0x1796800,0x18b4500,12,16,0xf77ec),
        4:(0x1794800,0x18b4600,12,11,0xf7838)}
SITE, NEW_SITE=0x9eab8c,0x18b4800
ROWS=73

def patch(src, font_path):
    assert sha256(src).hexdigest() in GOOD_HASHES, 'Expected Auto-Quest Rewards Preview'
    d=bytearray(src)
    u32=lambda src,o:unpack_from('<I',src,o)[0]
    assert u32(src,0xfcf6a0)==ROM+ATLAS
    cursor=POOL
    cache={}
    def write(o,data):
        assert len(data) and src[o:o+len(data)]==b'\xff'*len(data),(hex(o),len(data))
        d[o:o+len(data)]=data
    def ptr(o,a,b):
        assert u32(src,o)==ROM+a,(hex(o),hex(u32(src,o)))
        pack_into('<I',d,o,ROM+b)
    def ptr_text(o):
        return u32(src,o)-ROM
    def text(s,cells):
        nonlocal cursor
        if not s:
            raw=pack('<H',0xffff)
        else:
            for size in (12,11,10):
                font=ImageFont.truetype(str(font_path),size)
                l,t,r,b=font.getbbox(s,anchor='ls')
                w=max(r,round(font.getlength(s)))-min(0,l)+3
                if w<=cells*8 and b-t<=10:break
            else:
                raise ValueError(f'{s} exceeds {cells} cells ({w}px)')
            w=(w+7)//8*8
            mask=Image.new('L',(w,12))
            ImageDraw.Draw(mask).text((1-min(0,l),(12-(b-t))//2-t),s,255,font=font,anchor='ls')
            mask=mask.point(lambda p:255 if p>=108 else 0)
            ink=Image.new('L',mask.size)
            ink.paste(1,(0,0,*ink.size),mask.filter(ImageFilter.MaxFilter(3)))
            ink.paste(2,(0,0,*ink.size),mask)
            codes=[]
            for x in range(0,w,8):
                p=ink.crop((x,0,x+8,12)).tobytes()
                b=bytes(a|(h<<4) for a,h in zip(p[::2],p[1::2]))
                if b not in cache:
                    i=START+len(cache)
                    assert i<LIMIT
                    write(ATLAS+48*i,b)
                    cache[b]=i
                codes.append(cache[b])
            raw=pack('<'+'H'*(len(codes)+1),*codes,0xffff)
        a=cursor
        assert a+len(raw)<POOL+0x4000
        write(a,raw);cursor+=len(raw)
        return a

    # Keep the text-building routine's native slots. The now-empty GET! slot
    # supplies three extra cells for the previous 10-cell item name renderer.
    assert src[0xf7800:0xf7802]==bytes((10,0x20))
    d[0xf7800]=14
    # Do not let the already empty "GET!" painter erase the extended name.
    assert src[0xf7884:0xf7888]==bytes.fromhex('c9f794fd')
    d[0xf7884:0xf7888]=bytes.fromhex('c046c046')
    for o,s,w in ((0xf7740,'XP:',4),(0xfd4340,'Item:',6),(0xfd434c,'Item:',6),
                  (0xfd4350,'Key:',6),(0xfd4354,'No item found',21),
                  (0xfd4358,'Clear!',6),(0xfd435c,'Found!',6),(0xfd4360,'Failed',6)):
        ptr(o,ptr_text(o),text(s,w))

    names={}
    for line in Path(__file__).with_name('reward_names.tsv').read_text().splitlines():
        a,b,s=line.split('\t'); k=int(a),int(b)
        assert k not in names
        names[k]=s
    expected={tuple(src[SITE+44*i+j:SITE+44*i+j+2])
              for i in range(ROWS) for j in range(24,34,2)}
    assert set(names)=={k for k in expected if k[1]},set(names)^expected
    for category,(old,new,stride,count,ref) in TABLES.items():
        write(new,src[old:old+stride*count])
        ptr(ref,old,new)
        for (t,i),s in names.items():
            if t==category:
                assert 0<i<count
                pack_into('<I',d,new+stride*i,ROM+text(s,14))

    def decode(p):
        p-=ROM
        out=[]
        for i in range(9):
            c=unpack_from('<H',src,p+2*i)[0]
            if c==0xffff:return ''.join(out)
            if c==0:out.append(' ')
            elif 0xa4<=c<=0xbd:out.append(chr(65+c-0xa4))
            elif 0x2d5<=c<=0x2ee:out.append(chr(97+c-0x2d5))
            else:raise ValueError((hex(p),hex(c)))
        raise ValueError('Unterminated site name')
    write(NEW_SITE,src[SITE:SITE+44*ROWS])
    for i in range(ROWS):
        s=decode(u32(src,SITE+44*i))
        pack_into('<I',d,NEW_SITE+44*i,ROM+text(s,8))
        assert d[NEW_SITE+44*i+4:NEW_SITE+44*(i+1)]==src[SITE+44*i+4:SITE+44*(i+1)]
    ptr(0xf7738,SITE,NEW_SITE)
    assert src[SITE:SITE+44*ROWS]==d[SITE:SITE+44*ROWS]
    return d

if __name__=='__main__':
    a=ArgumentParser(description=__doc__)
    a.add_argument('source',type=Path);a.add_argument('output',type=Path)
    a.add_argument('--font',required=True,type=Path)
    opt=a.parse_args()
    data=patch(opt.source.read_bytes(),opt.font)
    with opt.output.open('xb') as f:f.write(data)
