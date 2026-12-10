#!/usr/bin/env python3
"""Localize two battle-only reward labels without changing their item IDs."""
import argparse
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
import struct
from PIL import Image, ImageDraw, ImageFont

BASE='6278a146890506b15fe3f1893d4a8ebd1568941cfe59fb1a8bdb69cf6dbb7ff6'
TARGET='07a852d02289b1e7ec2cc9c0f7e2f586af327113537bd80d00272dd5a850b20a'

def build(base, font_path):
    if sha256(base).hexdigest()!=BASE:
        raise ValueError('Expected the pinned integrated ROM.')
    dst=bytearray(base)
    d,g=0x1731000,0x1720000
    nd,ng=0x1e91000,0x1e80000
    def u32(pos): return struct.unpack_from('<I',base,pos)[0]
    def u16(pos): return struct.unpack_from('<H',base,pos)[0]
    assert u32(0xfc81d4)==0x8000000+d and u32(0xfc81d8)==0x8000000+g
    db=bytearray(base[d:d+0x305*20])
    gb=bytearray(base[g:g+0x10600])
    length=u16(g)
    assert length==0xffe0
    def tile(bank,i): return bytes(bank[2+i*32:2+(i+1)*32])
    originals=defaultdict(list)
    for i in range(length//32):
        originals[tile(gb,i)].append(i)
    spares=list(range(0x813,0x82f))+[i for v in originals.values() for i in v[1:]]
    xlat={i:v[0] for v in originals.values() for i in v[1:]}
    for i in range(0x305):
        at=i*20
        if db[at:at+20]==b'\xff'*20:
            continue
        assert db[at:at+12]==bytes.fromhex('080008000000004000000000')
        for t in range(4):
            slot=at+12+t*2
            old=struct.unpack_from('<H',db,slot)[0]
            if old in xlat:
                struct.pack_into('<H',db,slot,xlat[old])
    cache={t:v[0] for t,v in originals.items()}
    def alloc(pixels):
        if pixels not in cache:
            tile_id=spares.pop()
            gb[2+tile_id*32:2+(tile_id+1)*32]=pixels
            cache[pixels]=tile_id
        return cache[pixels]
    def pack_tile(img):
        a=img.tobytes()
        return bytes(x|(y<<4) for x,y in zip(a[::2],a[1::2]))
    font=ImageFont.truetype(str(font_path),13)
    first=0x2c7
    def install(pos,old,new):
        assert dst[pos:pos+len(old)]==old and len(old)==len(new)
        dst[pos:pos+len(new)]=new
    def blank(pos,b): install(pos,b'\xff'*len(b),b)
    def ptr(pos,old,new):
        install(pos,struct.pack('<I',0x8000000+old),struct.pack('<I',0x8000000+new))
    def add_item(i,label,name_addr,new_addr):
        nonlocal first
        l,t,r,b=font.getbbox(label)
        m=Image.new('L',(r-l,b-t))
        ImageDraw.Draw(m).text((-l,-t),label,255,font=font)
        w,h=m.size
        assert h<=13 and w<=96
        step=12
        art=Image.new('L',(((w+step-1)//step)*step,16))
        art.paste(15,(0,3,w,3+h),m.point(lambda a:255 if a>=100 else 0))
        codes=[]
        for x in range(0,art.width,step):
            code=first
            first+=1
            assert code<0x2d5 and base[d+code*20:d+(code+1)*20]==base[d:d+20]
            chunk=Image.new('L',(16,16))
            chunk.paste(art.crop((x,0,x+step,16)),(0,0))
            ids=[alloc(pack_tile(chunk.crop((i,j,i+8,j+8)))) for j in (0,8) for i in (0,8)]
            struct.pack_into('<4H',db,code*20+12,*ids)
            codes.append(code)
        blank(new_addr,struct.pack('<'+'H'*(len(codes)+1),*codes,0xffff))
        ptr(0x151d000+20*i,name_addr,new_addr)
    add_item(14,'Antidote',0x1da1ae,0x151f820)
    add_item(60,'Silver Stone',0x1db226,0x151f840)
    for i in range(0x305):
        at=i*20
        if 0x2c7<=i<first or db[at:at+20]==b'\xff'*20:
            continue
        assert db[at:at+12]==base[d+at:d+at+12]
        old=struct.unpack_from('<4H',base,d+at+12)
        cur=struct.unpack_from('<4H',db,at+12)
        assert all(tile(gb,after)==base[g+2+before*32:g+2+(before+1)*32]
                   for before,after in zip(old,cur)),hex(i)
    width,neww=0x2cff42,0x1e95000
    assert u32(0xfc81e0)==0x8000000+width
    wb=bytearray(base[width:width+0x1000])
    wb[0x2c7:first]=bytes([12])*(first-0x2c7)
    blank(neww,wb)
    ptr(0xfc81e0,width,neww)
    blank(nd,db)
    blank(ng,gb)
    ptr(0xfc81d4,d,nd)
    ptr(0xfc81d8,g,ng)
    if sha256(dst).hexdigest()!=TARGET:
        raise ValueError('Reproduction mismatch. Check the font file and Pillow version.')
    return dst

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('output',type=Path)
    p.add_argument('--font',type=Path,required=True)
    a=p.parse_args()
    with a.output.open('xb') as f:
        f.write(build(a.source.read_bytes(),a.font))
