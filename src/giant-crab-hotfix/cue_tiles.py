"""Repaint verified battle cue sprite fixtures without editing sprite tables."""
import argparse,hashlib
from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter,ImageFont
BASE_HASH='f03dbaefb8c56169020f57fcacff30fd31ffee559fb334d3879f8d0de269af83'
HELP=0x2d15ce
WARNING=0x2d3328
MOVE_HELP=0x2d17ae
MOVE_TILES=(2,3,4,5,7,8,9,10)
# Help reuses the first button tile in the bottom row; only these eight
# indexed tiles belong to the separate text sprite.
HELP_TILES=(4,5,6,7,11,12,13,14)
def ink(text,font,w,h,size,left=False):
    f=ImageFont.truetype(str(font),size)
    box=f.getbbox(text)
    im=Image.new('L',(box[2]-box[0],box[3]-box[1]))
    ImageDraw.Draw(im).text((-box[0],-box[1]),text,255,font=f)
    if im.width>w-4:
        im=im.resize((w-4,im.height),Image.Resampling.LANCZOS)
    im=im.point(lambda p:255 if p>=108 else 0)
    assert im.getbbox() and im.height<h-1
    mask=Image.new('L',(w,h))
    x=2 if left else (w-im.width)//2
    mask.paste(im,(x,(h-im.height)//2))
    return mask

def paint(text,font,w,h,size,colors,scale,left=False):
    a=ink(text,font,w,h,size,left)
    out=Image.new('L',(w,h),colors[0])
    out.paste(colors[1],(0,0,w,h),a.filter(ImageFilter.MaxFilter(5 if scale else 3)))
    if scale:out.paste(colors[2],(0,0,w,h),a.filter(ImageFilter.MaxFilter(3)))
    top=a.getbbox()[1]
    bot=a.getbbox()[3]-1
    for y in range(top,bot+1):
        p=(y-top)/max(1,(bot-top))
        band=colors[3] if p<.27 else colors[4] if p<.64 else colors[5]
        out.paste(band,(0,y,w,y+1),a.crop((0,y,w,y+1)))
    return out

def pack(im):
    for y in range(0,im.height,8):
        for x in range(0,im.width,8):
            b=im.crop((x,y,x+8,y+8)).tobytes()
            yield bytes(a|(b<<4) for a,b in zip(b[::2],b[1::2]))
def patch(src,font):
    assert hashlib.sha256(src).hexdigest()==BASE_HASH,'Expected the Battle Names English Preview'
    r=bytearray(src)
    h=paint('Help',font,32,16,11,(0,3,11,14,13,12),False,True)
    for i,b in zip(HELP_TILES,pack(h),strict=True):
        r[HELP+32*i:HELP+32*(i+1)]=b
    # The move screen shares the label's style but has a single R badge.
    # Retain the rightmost two columns of the badge in its shared tile.
    for j,(i,b) in enumerate(zip(MOVE_TILES,pack(h),strict=True)):
        off=MOVE_HELP+32*i
        new=bytearray(b)
        if j%4==0:
            new[::4]=src[off:off+32:4]
        r[off:off+32]=new
    a=paint('Enemy spotted!',font,112,16,12,(1,4,6,15,14,12),True)
    data=b''.join(pack(a))
    assert len(data)==0x380 and src[WARNING-2:WARNING]==b'\x80\x03'
    r[WARNING:WARNING+len(data)]=data
    allowed=set(range(WARNING,WARNING+len(data)))|{HELP+i*32+k for i in HELP_TILES for k in range(32)}
    allowed.update(MOVE_HELP+i*32+k for i in MOVE_TILES for k in range(32))
    assert all(i in allowed for i,(before,after) in enumerate(zip(r,src)) if before!=after)
    print('Updated both Help labels and the encounter cue. Button graphics and controls unchanged.')
    return r
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--font',type=Path,required=True)
    opt=p.parse_args()
    with opt.output.open('xb') as f:f.write(patch(opt.source.read_bytes(),opt.font))
