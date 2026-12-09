"""Localize Auto-Quest's first region banner, site card, and site names."""
import argparse
import csv
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from lz_utils import pack_literals, unpack_lz

BASE_HASH = '56e44e0eccc7210a3dd4ba63f351afec1ea2075cd184b5f48ee8a53eeda9794a'
ROM = 0x08000000
CARD, CARD_REF, CARD_COPY = 0x612e78, 0x103eec, 0x17ae000
REGION = 0x624bba
SITES, POOL, END = 0x9eab8c, 0x17af800, 0x17b0000
N = 73
GLYPHS = {' ':0}
GLYPHS.update({chr(65+i):0xa4+i for i in range(26)})
GLYPHS.update({chr(97+i):0x2d5+i for i in range(26)})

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

def patch(src, rows, font_path):
    assert sha256(src).hexdigest()==BASE_HASH
    out=bytearray(src)
    font=ImageFont.truetype(str(font_path),16)
    tiles=bytearray(unpack_lz(src,CARD))
    assert len(tiles)==0x14e0
    def erase(k):
        o=(k-2)*32
        b=tiles[o:o+32]
        tiles[o:o+32]=bytes((x&15 if x&15 not in (1,2) else 0) |
                           (x&240 if x>>4 not in (1,2) else 0) for x in b)
    # The source contains top and bottom halves of the Japanese labels.
    # Tiles 0x7d and 0x88 are shared by Time and Difficulty, so keep them
    # blank and use exclusively owned cells for the new glyphs.
    for k in (0x77,0x78,0x79,0x7b,0x7c,0x7d,0x82,0x83,0x84,0x86,0x87,
              0x88,0x8d,0x8e,0x8f,0x95,0x96,0x97):
        erase(k)
    for ks,word in (((0x82,0x83,0x84),'Level'),((0x86,0x87),'Time'),((0x96,0x97),'Diff')):
        raw=label(word,font,len(ks)*8,8,6,0)
        for i,k in enumerate(ks):
            o=(k-2)*32
            for j,u in enumerate(raw[32*i:32*i+32]):
                v=tiles[o+j]
                tiles[o+j]=(u&15 or v&15) | (u&240 or v&240)
    blob=pack_literals(tiles)
    assert unpack_lz(blob,0)==tiles
    assert CARD_COPY+len(blob)<=POOL
    assert src[CARD_COPY:CARD_COPY+len(blob)]==b'\xff'*len(blob)
    assert unpack_from('<I',src,CARD_REF)[0]==ROM+CARD
    out[CARD_COPY:CARD_COPY+len(blob)]=blob
    pack_into('<I',out,CARD_REF,ROM+CARD_COPY)

    # The first regional heading is a 13×3 tile sprite assembly.
    raw=label('Emerald Isles',font,104,24,14,2,True,True)
    old=src[REGION:REGION+len(raw)]
    assert len(raw)==0x4e0 and old!=raw
    assert {10,11,12,13,14,15} <= {k for x in old for k in (x>>4,x&15)}
    out[REGION:REGION+len(raw)]=raw

    assert len(rows)==N and len({row['English'] for row in rows})==N
    p=POOL
    for i,row in enumerate(rows):
        ptr=SITES+44*i
        assert int(row['index'])==i
        assert unpack_from('<I',src,ptr)[0]==ROM+int(row['offset'],16)
        name=row['English']
        assert 1<=len(name)<=8 and name.strip()==name, name
        raw=pack('<'+'H'*(len(name)+1), *(GLYPHS[c] for c in name), 0xffff)
        assert p+len(raw)<=END and src[p:p+len(raw)]==b'\xff'*len(raw)
        out[p:p+len(raw)]=raw
        pack_into('<I',out,ptr,ROM+p)
        assert out[ptr+4:ptr+44]==src[ptr+4:ptr+44]
        p+=len(raw)
    # Four commands are drawn by the map-label renderer. Keep native
    # indices/positions and only replace the associated text pointers.
    commands=((0x6234c0,'Quest'),(0x6234ca,'Dolls'),
              (0x6234e2,'Recap'),(0x6234ec,'Exit'))
    for i,(native,name) in enumerate(commands):
        ref=0x9ed15c+8*i
        assert unpack_from('<I',src,ref)[0]==ROM+native
        raw=pack('<'+'H'*(len(name)+1), *(GLYPHS[c] for c in name), 0xffff)
        assert p+len(raw)<=END and src[p:p+len(raw)]==b'\xff'*len(raw)
        out[p:p+len(raw)]=raw
        pack_into('<I',out,ref,ROM+p)
        assert out[ref+4:ref+8]==src[ref+4:ref+8]
        p+=len(raw)
    return out

if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('source',type=Path)
    a.add_argument('output',type=Path)
    a.add_argument('--font',required=True,type=Path)
    args=a.parse_args()
    with Path(__file__).with_name('quest_sites.tsv').open(encoding='utf-8',newline='') as f:
        rows=list(csv.DictReader(f,delimiter='\t'))
    with args.output.open('xb') as f:
        f.write(patch(args.source.read_bytes(),rows,args.font))
