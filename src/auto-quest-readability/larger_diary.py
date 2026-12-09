"""Redraw the 12 English diary openings with a larger, bolder face."""
from struct import pack_into, unpack_from
import string

from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROM=0x08000000
# Original resources are still intact behind the two earlier redirects.
# Validate every old pointer before repointing the currently active records.
OLD_OPENINGS=(0x179e9a0,0x179e9f4,0x179ea44,0x179eab4,0x179eb58,0x179ebb8,
              0x179ec28,0x179ec88,0x179ed30,0x179eda0,0x179ee28,0x179eee8)
STOCK_THEMES=(
    (0x294642,0x2957e4,0x2957c2,0x2d0142),
    (0x29c086,0x29d228,0x29d206,0x2d0222),
    (0x2a34ea,0x2a468c,0x2a466a,0x2d0302),
    (0x2aacae,0x2abe50,0x2abe2e,0x2d03e2),
    (0x2b2672,0x2b3814,0x2b37f2,0x2d04c2),
    (0x2b9a36,0x2babd8,0x2babb6,0x2d05a2),
    (0x2c11ba,0x2c235c,0x2c233a,0x2d0682),
)
TABLE=0xfc81d4
FIRST=0x2d5
ALPHABET=string.ascii_lowercase+" !?.,'-&()+:/@"
COUNT=0xe0
# Leave the existing battle font untouched. Each diary theme gets a
# separate extended copy; the original Japanese glyphs and palette stay intact.
REGION=0x1930000
STRIDE=0x15000

def romptr(d,o):
    p=unpack_from('<I',d,o)[0]
    assert ROM<=p<ROM+len(d),hex(p)
    return p-ROM

def split_script(src,font):
    bank=[]; lookup={}; scripts=[]
    native_width=romptr(src,TABLE+16+12)
    def read(origin,limit):
        vals=[]
        while (v:=unpack_from('<H',src,origin+2*len(vals))[0])!=0xffff:
            vals.append(v)
            assert len(vals)<=limit
        return vals+[0xffff]
    for i in range(12):
        ref=0xfd1cc4+4*i
        active=romptr(src,ref)
        assert 0x18a0000<=active<0x18a0c00
        before=read(active,60)
        vals=read(OLD_OPENINGS[i],100)
        out=[]; run=''; prior=iter(before)
        def tokenize(run,sizes):
            if not run:
                assert not sizes
                return []
            w=sum(sizes)
            assert 0<w<=96 and 1<=len(sizes)<=6
            assert all(x==16 for x in sizes[:-1])
            l,t,r,b=font.getbbox(run,anchor='ls')
            shape=Image.new('L',(max(1,r-min(0,l)),16))
            ImageDraw.Draw(shape).text((-min(0,l),12),run,255,font=font,anchor='ls')
            if shape.width>w-2:
                shape=shape.resize((w-2,16),Image.Resampling.LANCZOS)
            shape=shape.point(lambda p:255 if p>=108 else 0)
            mask=Image.new('L',(w,16))
            mask.paste(shape,(1,0))
            img=Image.new('L',mask.size)
            img.paste(1,(0,0,*img.size),mask.filter(ImageFilter.MaxFilter(3)))
            img.paste(15,(0,0,*img.size),mask)
            result=[]
            for x,width in zip(range(0,w,16),sizes):
                key=img.crop((x,0,x+16,16)).tobytes(),width
                if key not in lookup:
                    lookup[key]=0x300+len(bank)
                    bank.append(key)
                result.append(lookup[key])
            return result
        for v in vals:
            if 0xa4<=v<=0xbd: run+=chr(65+v-0xa4)
            elif FIRST<=v<FIRST+len(ALPHABET):run+=ALPHABET[v-FIRST]
            elif v==0:run+=' '
            else:
                sizes=[]
                while (old:=next(prior))!=v:
                    assert 0x300<=old<0x1000,(i,old,v)
                    sizes.append(src[native_width+old])
                out.extend(tokenize(run,sizes))
                out.append(v);run=''
        assert next(prior,None) is None and len(out)==len(before)
        scripts.append((ref,out))
    return bank,scripts

def patch(src,fontpath):
    d=bytearray(src)
    donor,dgfx,_,_=([romptr(src,TABLE+i) for i in (0,4,8,12)])
    donor_max=unpack_from('<H',src,dgfx)[0]//32
    font=ImageFont.truetype(str(fontpath),14)
    bank,scripts=split_script(src,font)
    cursor=0x19d0000
    for ref,words in scripts:
        raw=b''.join(x.to_bytes(2,'little') for x in words)
        assert d[cursor:cursor+len(raw)]==b'\xff'*len(raw)
        d[cursor:cursor+len(raw)]=raw
        pack_into('<I',d,ref,ROM+cursor)
        cursor+=len(raw)
    for theme in range(1,8):
        ref=TABLE+16*theme
        desc,gfx,pal,width=STOCK_THEMES[theme-1]
        assert romptr(src,ref)==0x1820000+(theme-1)*0x12000
        assert romptr(src,ref+8)==pal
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
                tile=bytes(src[p:p+32])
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

