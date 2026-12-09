"""Tighten cramped sort icons and over-spaced battle names seen in QA."""
import argparse,hashlib,struct
from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter,ImageFont

BASE_HASH='b0a164a531a32223658c586b8f1d1746c297199826f3f24959b29a7e4adf611c'
ROM=0x8000000
GFX,DESC=0x1720000,0x1731000
STRINGS=0x1793a20
# Locally drawn small glyphs, not an antialiased font squeezed into an
# eight-pixel tile. The taller ascenders restore the difference between
# upper and lowercase, especially in Element and Category.
SORT_GLYPHS={
 'S':('.###','#...','.##.','...#','...#','###.'),
 'N':('#..#','##.#','##.#','#.##','#.##','#..#'),
 'E':('####','#...','###.','#...','#...','####'),
 'C':('.###','#...','#...','#...','#...','.###'),
 'a':('...','...','##.','..#','###','###'),
 'e':('...','...','.##','###','#..','.##'),
 'g':('...','...','.##','#.#','.##','##.'),
 'l':('#.','#.','#.','#.','#.','.#'),
 'm':('.....','.....','##.#.','#.#.#','#.#.#','#.#.#'),
 'n':('...','...','##.','#.#','#.#','#.#'),
 'o':('...','...','.#.','#.#','#.#','.#.'),
 'r':('..','..','##','#.','#.','#.'),
 't':('#.','##','#.','#.','#.','.#'),
 'y':('...','...','#.#','#.#','.##','##.'),
 '.':('.','.','.','.','.','#'),
 ':':('.','.','#','.','.','#'),
}
def pack(im):
    for y in range(0,im.height,8):
        for x in range(0,im.width,8):
            b=im.crop((x,y,x+8,y+8)).tobytes()
            yield bytes(a|(b<<4) for a,b in zip(b[::2],b[1::2]))
def small(label,width):
    im=Image.new('L',(width,8))
    x=1
    for c in label:
        rows=SORT_GLYPHS[c]
        for j,row in enumerate(rows):
            for i,v in enumerate(row):
                if v=='#':
                    assert x+i<width-1,label
                    im.putpixel((x+i,j+1),255)
        x+=len(rows[0])+1
    out=Image.new('L',im.size)
    out.paste(14,(0,0,width,8),im.filter(ImageFilter.MaxFilter(3)))
    out.paste(2,(0,0,width,8),im)
    return b''.join(pack(out))

def patch(src,fontpath):
    assert hashlib.sha256(src).hexdigest()==BASE_HASH
    r=bytearray(src)
    # From verified Talisdam sprite maps. Output may not spill into an
    # adjacent mode: several records omit empty native tiles.
    for off,label,top,bottom in ((0x61c114,'Sort:',0,4),(0x61c194,'No.',4,4),
      (0x61c374,'Element',3,4),(0x61c294,'Category',3,4),(0x61c454,'Name',2,3)):
        raw=bytes(top*32)+small(label,8*bottom)
        assert set(v for x in src[off:off+len(raw)] for v in (x>>4,x&15))<={0,2,14}
        r[off:off+len(raw)]=raw
    length=struct.unpack_from('<H',src,GFX)[0]
    assert length==0xfc60
    assert struct.unpack_from('<I',src,0xbd32c)[0]==ROM+0x1792000
    assert struct.unpack_from('<I',src,0x104a98)[0]==ROM+0x1738000
    blank=src[DESC:DESC+20]; code=0x265; cursor=STRINGS
    font=ImageFont.truetype(str(fontpath),12)
    for label,refs in (
        ('Wisp',((0x17920ac,0x973a04e),)),
    ):
        im=Image.new('L',(64,16))
        mask=Image.new('L',im.size)
        x,y,*_=font.getbbox(label)
        ImageDraw.Draw(mask).text((-x,3-y),label,255,font=font)
        mask=mask.point(lambda p:255 if p>=108 else 0)
        right=mask.getbbox()[2]
        assert 0<right<=48
        im.paste(15,(0,0,64,16),mask)
        start=code
        for x in range(0,right,16):
            raw=b''.join(pack(im.crop((x,0,x+16,16))))
            offset=GFX+2+length
            assert src[offset:offset+128]==b'\xff'*128
            r[offset:offset+128]=raw
            d=DESC+code*20
            assert src[d:d+20]==blank
            tile=length//32
            r[d:d+20]=blank[:12]+struct.pack('<4H',tile,tile+1,tile+2,tile+3)
            code+=1
            length+=128
        blob=struct.pack(f'<{code-start+1}H',*range(start,code),0xffff)
        assert src[cursor:cursor+len(blob)]==b'\xff'*len(blob)
        r[cursor:cursor+len(blob)]=blob
        for ref,expected in refs:
            assert struct.unpack_from('<I',src,ref)[0]==expected
            struct.pack_into('<I',r,ref,ROM+cursor)
        cursor+=len(blob)
    # The HUD displays native 8-pixel glyphs, not packed ticker tiles.
    # Retain the native codes and remove only the extra blank cell.
    p=0x1736112
    hud=struct.unpack_from('<8H',src,p)
    assert hud[0]==0xaa and hud[2]==0 and hud[-1]==0xffff
    blob=struct.pack('<7H',*hud[:2],*hud[3:])
    assert src[cursor:cursor+len(blob)]==b'\xff'*len(blob)
    r[cursor:cursor+len(blob)]=blob
    for ref,expected in ((0x17386b0,0x9736112),(0x1739018,0x973a666)):
        assert struct.unpack_from('<I',src,ref)[0]==expected
        struct.pack_into('<I',r,ref,ROM+cursor)
    assert length<=0xffe0
    struct.pack_into('<H',r,GFX,length)
    return r
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--font',required=True,type=Path)
    arg=p.parse_args()
    out=patch(arg.source.read_bytes(),arg.font)
    with arg.output.open('xb') as f:f.write(out)
