"""Compose GBA dialogue at native pixel size with explicit letter spacing."""
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont

@lru_cache(maxsize=400)
def tile(fontpath,size,c):
    font=ImageFont.truetype(fontpath,size)
    l,t,r,b=font.getbbox(c,anchor='ls')
    # Draw against a fixed baseline so descenders remain distinguishable.
    u=Image.new('L',(max(1,r-l)+2,12))
    ImageDraw.Draw(u).text((1-l,9),c,255,font=font,anchor='ls')
    u=u.point(lambda v:255 if v>=115 else 0)
    box=u.getbbox()
    assert box is not None,repr(c)
    return u.crop((box[0],0,box[2],12))

def letter_layout(s,fontpath,size=13):
    assert s.strip()==s and '  ' not in s
    out=[]
    x=1
    for word in s.split(' '):
        if out: x+=2 # 3 blank pixels between words including the letter gap
        for c in word:
            im=tile(str(fontpath),size,c)
            out.append((x,im))
            x+=im.width+1
    return x,out

def panel(s,n,fontpath,size=13):
    w,parts=letter_layout(s,fontpath,size)
    assert w<=n*8,(s,w,n*8)
    width=n*8
    mask=Image.new('L',(width,12))
    for x,im in parts:
        mask.paste(im,(x,0))
    ink=mask.tobytes()
    # Pure bright letters on the dark panel. No full outline: it was filling
    # the tiny counters and tracking gaps. The alternate bank has a one-pixel
    # downward shadow only, used by transparent panels.
    for x in range(0,width,8):
        normal=[];alternate=[]
        for y in range(12):
            for j in range(8):
                ix=y*width+x+j
                set_=ink[ix]>0
                normal.append(2 if set_ else 3)
                alternate.append(2 if set_ else 1 if y and ink[ix-width] else 0)
        yield tuple(bytes(a|(b<<4) for a,b in zip(layer[::2],layer[1::2]))
                    for layer in (normal,alternate))
