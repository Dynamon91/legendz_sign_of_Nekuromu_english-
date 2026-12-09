"""Repaint only Ruby Peaks and Sky Island's native Auto-Quest sprite tiles."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import unpack_from
from PIL import Image, ImageDraw, ImageFilter, ImageFont

BASE_HASH='2c2c16a384da010faea34323c91383c4855cd158889473cde51d19c4b8cea676'
WHITE_OR_TEAL={0,1,5,10,11,12,13,14,15}
ATLAS=0x624a3a
DESCRIPTORS=(0x624860,0x6248f2,0x624984)
NAMES=('Emerald Isles','Ruby Peaks','Sky Island')
# Eight native sprite pieces. The descriptor lists the tile indices
# in this OBJ order, not a row-major rectangular "banner" asset.
PIECES=((0,0,4,2),(4,0,4,2),(8,0,4,2),(12,0,1,2),
        (0,2,4,1),(4,2,4,1),(8,2,4,1),(12,2,1,1))
SHARED={0x33,0x56}

def label(text, font, width, height, ink_height, top, centered=False, teal=False):
    l,t,r,b=font.getbbox(text)
    textmask=Image.new('L',(r-l,b-t))
    ImageDraw.Draw(textmask).text((-l,-t),text,font=font,fill=255)
    target=min(width-2,textmask.width) if teal else min(width-2, round(textmask.width*ink_height/textmask.height))
    textmask=textmask.resize((target,ink_height),Image.Resampling.LANCZOS)
    textmask=textmask.point(lambda p:255 if p>=108 else 0)
    mask=Image.new('L',(width,height))
    mask.paste(textmask,((width-target)//2 if centered else 1,top))
    canvas=Image.new('L',mask.size)
    canvas.paste(1,(0,0,width,height),mask.filter(ImageFilter.MaxFilter(3)))
    for y in range(height):
        for x in range(width):
            if mask.getpixel((x,y)):
                canvas.putpixel((x,y),2 if not teal else 15-min(5, (y-top)*6//ink_height))
    result=bytearray()
    for y in range(0,height,8):
        for x in range(0,width,8):
            b=canvas.crop((x,y,x+8,y+8)).tobytes()
            result.extend(a|b<<4 for a,b in zip(b[::2],b[1::2]))
    return bytes(result)

def grid(rom,idx):
    base=DESCRIPTORS[idx]
    assert unpack_from('<2H',rom,base)==(0x40,0x4e)
    words=unpack_from('<39H',rom,base+0x44)
    out={}
    it=iter(words)
    for x,y,w,h in PIECES:
        for dy in range(h):
            for dx in range(w):
                out[x+dx,y+dy]=next(it)
    assert len(out)==39
    return out

def patch(src,fontpath):
    assert sha256(src).hexdigest()==BASE_HASH
    assert unpack_from('<H',src,ATLAS-2)[0]==0xec0
    grids=[grid(src,i) for i in range(3)]
    ruby,sky=(set(g.values()) for g in grids[1:])
    assert ruby&sky==SHARED and not ((ruby|sky)&set(grids[0].values()))
    assert ruby|sky==set(range(0x33,0x76))
    font=ImageFont.truetype(str(fontpath),16)
    out=bytearray(src)
    written=set()
    for i,layout in enumerate(grids[1:],1):
        # Use only the tiles that every source layout actually contains.
        # Right-edge tiles shared by the two regions are blanked once.
        pixels=[]
        if i==1:
            # Ruby's descriptor reuses a blank tile between the words.
            one=label('Ruby',font,32,24,14,4,True,True)
            two=label('Peaks',font,40,24,14,4,True,True)
            for y in range(3):
                pixels.append(bytes(32)+one[y*128:(y+1)*128]+bytes(64)+two[y*160:(y+1)*160]+bytes(32))
        else:
            narrow=label(NAMES[i],font,72,24,14,4,True,True)
            for y in range(3):
                pixels.append(bytes(2*32)+narrow[y*288:(y+1)*288]+bytes(2*32))
        graphic=b''.join(pixels)
        for (x,y),tile in layout.items():
            n=32*(13*y+x)
            b=graphic[n:n+32]
            pos=ATLAS+tile*32
            assert set(k for q in src[pos:pos+32] for k in (q&15,q>>4))<=WHITE_OR_TEAL
            if tile in SHARED:
                assert not any(b), (i,x,y,tile)
            if tile in written:
                assert out[pos:pos+32]==b
            out[pos:pos+32]=b
            written.add(tile)
    assert written==ruby|sky
    assert out[:ATLAS+0x33*32]==src[:ATLAS+0x33*32]
    assert out[ATLAS+0x76*32:]==src[ATLAS+0x76*32:]
    return out

if __name__=='__main__':
    a=ArgumentParser(description=__doc__)
    a.add_argument('source',type=Path);a.add_argument('output',type=Path)
    a.add_argument('--font',required=True,type=Path)
    args=a.parse_args()
    patched=patch(args.source.read_bytes(),args.font)
    with args.output.open('xb') as f:f.write(patched)
