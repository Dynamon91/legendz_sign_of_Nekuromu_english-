"""Fix clipped Help lettering and pack the Giant Crab entrance name."""
from pathlib import Path
import argparse,hashlib,struct
from PIL import Image,ImageDraw,ImageFont
from cue_tiles import paint,pack,HELP,HELP_TILES,MOVE_HELP,MOVE_TILES
BASE_HASH='ac6ddce9e530b0e41bb6a6cd6c63c57a4748dc419e0e9b13c44d86aeabe6b505'
ROM=0x8000000
STD,END,CLONE,STRING=0x1738000,0x17399e0,0x1792000,0x1793a00
TICKER,CRAB_SHORT=0xbd32c,0x17386b0
DESC,GFX,CODE=0x1731000,0x1720000,0x260
def patch(src,smallfont,bigfont):
    if hashlib.sha256(src).hexdigest()!=BASE_HASH:
        raise ValueError('Expected Battle Cues English Preview')
    r=bytearray(src)
    # The gold trim covers the bottom of both overlays. Raise the English
    # glyphs without moving either sprite, its shoulder-button badges, or UI.
    help_art=paint('Help',smallfont,32,16,11,(0,3,11,14,13,12),False,True)
    raised=Image.new('L',(32,16))
    assert help_art.getbbox()[1]>=2
    raised.paste(help_art,(0,-2))
    changes=set()
    for pos,mapping,single in ((HELP,HELP_TILES,False),(MOVE_HELP,MOVE_TILES,True)):
        for j,(i,b) in enumerate(zip(mapping,pack(raised),strict=True)):
            off=pos+i*32
            data=bytearray(b)
            if single and j%4==0:data[::4]=src[off:off+32:4]
            r[off:off+32]=data
            changes.update(range(off,off+32))
    # Keep the existing abbreviated HUD name. Only the ticker uses the
    # packed full name so the wide native one-glyph-per-letter spacing goes away.
    assert struct.unpack_from('<I',src,TICKER)[0]==ROM+STD
    assert struct.unpack_from('<I',src,CRAB_SHORT)[0]==0x09736112
    data=bytearray(src[STD:END])
    font=ImageFont.truetype(str(bigfont),13)
    word='Giant Crab'
    l,t,w,b=font.getbbox(word)
    mask=Image.new('L',(w-l,b-t))
    ImageDraw.Draw(mask).text((-l,-t),word,255,font=font)
    mask=mask.point(lambda p:255 if p>=100 else 0)
    width=(mask.width+15)//16*16
    img=Image.new('L',(width,16))
    img.paste(15,(0,3,mask.width,3+mask.height),mask)
    gfxlen=struct.unpack_from('<H',src,GFX)[0]
    assert gfxlen==0xf9e0
    blank=src[DESC:DESC+20]
    graphics=bytearray()
    for i,x in enumerate(range(0,width,16)):
        bits=b''.join(pack(img.crop((x,0,x+16,16))))
        d=DESC+(CODE+i)*20
        assert src[d:d+20]==blank
        tile=(gfxlen+len(graphics))//32
        r[d:d+20]=blank[:12]+struct.pack('<4H',tile,tile+1,tile+2,tile+3)
        changes.update(range(d,d+20))
        graphics.extend(bits)
    assert gfxlen+len(graphics)<=0xffe0
    g=GFX+2+gfxlen
    assert src[g:g+len(graphics)]==b'\xff'*len(graphics)
    r[g:g+len(graphics)]=graphics
    struct.pack_into('<H',r,GFX,gfxlen+len(graphics))
    change=CRAB_SHORT-STD
    struct.pack_into('<I',data,change,ROM+STRING)
    assert CLONE+len(data)<=STRING
    blob=struct.pack(f'<{width//16+1}H',*range(CODE,CODE+width//16),0xffff)
    for p,s in ((CLONE,data),(STRING,blob)):
        assert src[p:p+len(s)]==b'\xff'*len(s)
        r[p:p+len(s)]=s
        changes.update(range(p,p+len(s)))
    struct.pack_into('<I',r,TICKER,ROM+CLONE)
    changes.update((*range(TICKER,TICKER+4),*range(GFX,GFX+2),*range(g,g+len(graphics))))
    assert all(i in changes for i,(before,after) in enumerate(zip(src,r)) if before!=after)
    print('Raised both Help labels and packed the Giant Crab ticker name.')
    return r
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--small-font',type=Path,required=True)
    p.add_argument('--large-font',type=Path,required=True)
    o=p.parse_args()
    with o.output.open('xb') as f:f.write(patch(o.source.read_bytes(),o.small_font,o.large_font))
