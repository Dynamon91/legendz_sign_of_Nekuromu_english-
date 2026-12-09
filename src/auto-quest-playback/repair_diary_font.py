"""Supply the native scrolling diary renderer with its missing English glyphs."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from
import string

from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROM=0x08000000
INPUTS={
    '6dbda5ec1faee62b63b52ba03e91eb9e89e65d9298e814a45dcb3e5e8d5ac942',
    '008295b7ffc39a85d81456172ec19e6c2029edc7e89e3dd1bb3bb73588c7302e',
}
TABLE=0xfc81d4
FIRST=0x2d5
ALPHABET=string.ascii_lowercase+" !?.,'-&()+:/@"
COUNT=0xe0
# Leave the existing battle font untouched. Each diary theme gets a
# separate extended copy; the original Japanese glyphs and palette stay intact.
REGION=0x1820000
STRIDE=0x12000

def romptr(d,o):
    p=unpack_from('<I',d,o)[0]
    assert ROM<=p<ROM+len(d),hex(p)
    return p-ROM

def split_script(src,font):
    bank=[]; lookup={}; scripts=[]
    for i in range(12):
        ref=0xfd1cc4+4*i
        origin=romptr(src,ref)
        assert 0x179e9a0<=origin<=0x179eee8
        vals=[]
        while (v:=unpack_from('<H',src,origin+2*len(vals))[0])!=0xffff:
            vals.append(v)
            assert len(vals)<=100
        out=[]; run=''
        def tokenize(run):
            if not run:return []
            bitmap=Image.new('L',(round(font.getlength(run))+2,16))
            ImageDraw.Draw(bitmap).text((1,12),run,255,font=font,anchor='ls')
            mask=bitmap.point(lambda p:255 if p>=108 else 0)
            img=Image.new('L',bitmap.size)
            img.paste(1, (0,0,*bitmap.size), mask.filter(ImageFilter.MaxFilter(3)))
            img.paste(15,(0,0,*bitmap.size),mask)
            result=[]
            for x in range(0,img.width,16):
                w=min(img.width-x,16)
                key=(img.crop((x,0,x+16,16)).tobytes(),w)
                if key not in lookup:
                    lookup[key]=0x300+len(bank)
                    bank.append(key)
                result.append(lookup[key])
            return result
        for v in vals+[0xffff]:
            if 0xa4<=v<=0xbd: run+=chr(65+v-0xa4)
            elif FIRST<=v<FIRST+len(ALPHABET):run+=ALPHABET[v-FIRST]
            elif v==0:run+=' '
            else:
                parts=tokenize(run)
                assert len(parts)<=6,(i,run,len(parts))
                out.extend(parts)
                out.append(v);run=''
        assert len(out)<=60,(i,len(out))
        assert max(len(row) for row in b''.join(v.to_bytes(2,'little') for v in out).split(b'\xfd\xff'))<=16
        scripts.append((ref,out))
    return bank,scripts

def patch(src,fontpath):
    assert sha256(src).hexdigest() in INPUTS, 'Expected cumulative Diary Hotfix main or lab ROM'
    d=bytearray(src)
    donor,dgfx,_,_=([romptr(src,TABLE+i) for i in (0,4,8,12)])
    donor_max=unpack_from('<H',src,dgfx)[0]//32
    font=ImageFont.truetype(str(fontpath),11)
    bank,scripts=split_script(src,font)
    cursor=0x18a0000
    for ref,words in scripts:
        raw=b''.join(x.to_bytes(2,'little') for x in words)
        assert d[cursor:cursor+len(raw)]==b'\xff'*len(raw)
        d[cursor:cursor+len(raw)]=raw
        pack_into('<I',d,ref,ROM+cursor)
        cursor+=len(raw)
    for theme in range(1,8):
        ref=TABLE+16*theme
        desc,gfx,pal,width=([romptr(src,ref+i) for i in (0,4,8,12)])
        assert pal-desc==20*COUNT and gfx-pal==34
        length=unpack_from('<H',src,gfx)[0]
        assert length%32==0 and 0x6200<=length<=0x68a0
        tiles=bytearray(src[gfx+2:gfx+2+length])
        cache={}
        for i in range(0,len(tiles),32):
            cache.setdefault(bytes(tiles[i:i+32]),i//32)
        blank=src[desc:desc+20]
        assert unpack_from('<4H',blank,12)==(0,0,0,0)
        exdesc=bytearray(src[desc:pal]+blank*(0x300+len(bank)-COUNT))
        exwidth=bytearray(src[width:width+COUNT]+bytes([8])*(0x300+len(bank)-COUNT))
        for i,ch in enumerate(ALPHABET,FIRST):
            row=src[donor+20*i:donor+20*(i+1)]
            ids=[]
            for j in unpack_from('<4H',row,12):
                assert j<donor_max
                p=dgfx+2+32*j
                tile=src[p:p+32]
                if tile not in cache:
                    cache[tile]=len(tiles)//32
                    tiles.extend(tile)
                ids.append(cache[tile])
            p=i*20
            # Reuse the theme's native 16x16 sprite header.
            exdesc[p:p+12]=src[desc+20:desc+32]
            pack_into('<4H',exdesc,p+12,*ids)
            exwidth[i]=5 if ch==' ' else 4 if ch in "il!.,':" else 7 if ch in 'mw@' else 6
        for i,(pixels,advance) in enumerate(bank,0x300):
            ids=[]
            for y in (0,8):
                for x in (0,8):
                    raw=bytes((pixels[16*j+k] | (pixels[16*j+k+1]<<4))
                              for j in range(y,y+8) for k in range(x,x+8,2))
                    if raw not in cache:
                        cache[raw]=len(tiles)//32;tiles.extend(raw)
                    ids.append(cache[raw])
            p=i*20
            exdesc[p:p+12]=src[desc+20:desc+32]
            pack_into('<4H',exdesc,p+12,*ids)
            exwidth[i]=advance
        payload=bytes(exdesc)+bytes(exwidth)+len(tiles).to_bytes(2,'little')+tiles
        dest=REGION+(theme-1)*STRIDE
        assert len(payload)<STRIDE and len(tiles)<=0xffe0,(theme,hex(len(payload)),hex(len(tiles)))
        assert d[dest:dest+len(payload)]==b'\xff'*len(payload)
        d[dest:dest+len(payload)]=payload
        pack_into('<I',d,ref,ROM+dest)
        pack_into('<I',d,ref+4,ROM+dest+len(exdesc)+len(exwidth))
        pack_into('<I',d,ref+12,ROM+dest+len(exdesc))
    return d

if __name__=='__main__':
    a=ArgumentParser(description=__doc__)
    a.add_argument('--font',required=True,type=Path)
    a.add_argument('source',type=Path); a.add_argument('output',type=Path)
    p=a.parse_args()
    with p.output.open('xb') as f:f.write(patch(p.source.read_bytes(),p.font))
