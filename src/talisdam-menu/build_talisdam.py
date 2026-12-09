"""Repaint Talisdam care controls and Skill List sort sprites."""
from pathlib import Path
import argparse,hashlib,struct
from PIL import Image,ImageDraw,ImageFilter,ImageFont
from lz_utils import unpack_lz,pack_literals
BASE_HASH='6ef25d137f050d79b2b6a84850d23f5fea2b1c88c10dd56fc625a29c5601f573'
ROM=0x08000000
CARE_SOURCE,CARE_COPY,CARE_REF=0x618424,0x1789000,0x103c94
CARE_START=0x5d
SORT=0x61c074
MODES=((0x61c194,'No.',4,4),(0x61c374,'Element',3,4),
       (0x61c294,'Category',3,4),(0x61c454,'Name',2,3))
def mask(text,font,width,max_height):
    x,y,a,b=font.getbbox(text)
    im=Image.new('L',(a-x,b-y))
    ImageDraw.Draw(im).text((-x,-y),text,fill=255,font=font)
    if im.width>width:
        im=im.resize((width,im.height),Image.Resampling.LANCZOS)
    if im.height>max_height:
        im=im.resize((im.width,max_height),Image.Resampling.LANCZOS)
    im=im.point(lambda p:255 if p>=108 else 0)
    assert im.getbbox() and im.height<=max_height,(text,im.size)
    return im

def art(text,font,w,h,y,outline,left=1):
    m=mask(text,font,w-left-1,h-y-1)
    bits=Image.new('L',(w,h))
    bits.paste(m,(left,y))
    canvas=Image.new('L',(w,h))
    canvas.paste(outline,(0,0,w,h),bits.filter(ImageFilter.MaxFilter(3)))
    canvas.paste(2,(0,0,w,h),bits)
    return canvas

def pack(im):
    for y in range(0,im.height,8):
        for x in range(0,im.width,8):
            b=im.crop((x,y,x+8,y+8)).tobytes()
            yield bytes(a|(b<<4) for a,b in zip(b[::2],b[1::2]))
def patch(src,fontpath):
    assert hashlib.sha256(src).hexdigest()==BASE_HASH,'Expected Reborn Names English Preview'
    r=bytearray(src)
    allowed=set()
    care=bytearray(unpack_lz(src,CARE_SOURCE))
    assert len(care)==0xa80
    care_font=ImageFont.truetype(str(fontpath),8)
    for name,w,upper,lower in (('Polish',24,0x93,0x9f),('Switch Doll',48,0x96,0xa2)):
        img=art(name,care_font,w,16,4,1)
        mapping=[top+i for top in (upper,lower) for i in range(w//8)]
        for idx,tile in zip(mapping,pack(img),strict=True):
            p=(idx-CARE_START)*32
            assert set(v for x in care[p:p+32] for v in (x>>4,x&15))<={0,1,2}
            care[p:p+32]=tile
    blob=pack_literals(care)
    assert unpack_lz(blob,0)==care
    assert len(blob)<0x1000 and src[CARE_COPY:CARE_COPY+len(blob)]==b'\xff'*len(blob)
    assert struct.unpack_from('<I',r,CARE_REF)[0]==ROM+CARE_SOURCE
    r[CARE_COPY:CARE_COPY+len(blob)]=blob
    struct.pack_into('<I',r,CARE_REF,ROM+CARE_COPY)
    allowed.update(range(CARE_COPY,CARE_COPY+len(blob)))
    allowed.update(range(CARE_REF,CARE_REF+4))
    mini=ImageFont.truetype(str(fontpath),8)
    # The Select badge occupies the first two columns of tiles. The four
    # bottom-row tiles after it hold the Japanese Sort prefix.
    prefix=art('Sort:',mini,32,8,1,14,left=1)
    for i,b in enumerate(pack(prefix),5):
        p=SORT+i*32
        assert set(v for x in src[p:p+32] for v in (x>>4,x&15))<={0,2,14}
        r[p:p+32]=b
        allowed.update(range(p,p+32))
    # The source records omit blank tiles. Stock VRAM expands them into
    # a full four-tile row. Respect each original record's byte count.
    for p,label,top,bottom in MODES:
        img=art(label,mini,bottom*8,8,1,14,left=0)
        data=bytes(top*32)+b''.join(pack(img))
        assert set(v for x in src[p:p+len(data)] for v in (x>>4,x&15))<={0,2,14}
        r[p:p+len(data)]=data
        allowed.update(range(p,p+len(data)))
    assert all(i in allowed for i,(before,after) in enumerate(zip(src,r)) if before!=after)
    print('Localized Doll Care controls, Sort label, and all four sort options.')
    return r
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--font',type=Path,required=True)
    opt=p.parse_args()
    with opt.output.open('xb') as f:f.write(patch(opt.source.read_bytes(),opt.font))
