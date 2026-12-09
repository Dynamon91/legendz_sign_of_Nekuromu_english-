"""Localize five native scrolling-diary entries and the Middlesouth arrival subtitle."""
import argparse
from hashlib import sha256
from pathlib import Path
from struct import pack,pack_into,unpack_from
from PIL import Image,ImageDraw,ImageFilter,ImageFont

BASE='55b1624a061f01c37eec8a5773dfa2764abfe5c1a86b90627d2dd1895a148667'
ROM=0x08000000
THEMES=0xfc81d4
FIRST=0x3fe
STRIDE=0x16000
FONT_POOL=0x1610000
DIARY_POOL=0x18e0000
BANNER_TABLE=0x18d1800
BANNER_TEXT=0x18d1c20
ARRIVAL_LITERAL=0xbe030
RECORDS=(
 (0x9edef6,(0xfd1d08,),41,(
  'Sand.','Everywhere.','So dusty!',"Wish I'd",'brought','a mask...')),
 (0x9ee6dc,(0xfd1d68,),58,(
  'All was well','until','I met','a foe!','We said hi,','then parted.','They were','actually','pretty','nice!')),
 (0x9ee90e,(0xfd1d80,),23,(
  'Further on,','I found a','breezy','spot!')),
 (0x9eeb98,(0xfd1db0,),35,(
  'I...','just love','the wind!','A good breeze','makes me feel','stronger!')),
 (0x9ef190,tuple(range(0xfd1e84,0xfd1e98,4)),17,(
  'All my','stats','went up!')),
 (0x9ef2a4,(0xfd1eac,),27,(
  "I'm tired.",'I wonder',"when they'll",'show up.')),
)

def store(d,o,payload):
    assert d[o:o+len(payload)]==b'\xff'*len(payload),hex(o)
    d[o:o+len(payload)]=payload

def tiles(mask):
    for y in (0,8):
        for x in (0,8):
            pix=mask.crop((x,y,x+8,y+8)).tobytes()
            yield bytes(a|b<<4 for a,b in zip(pix[::2],pix[1::2]))

def build(src,font_file):
    assert sha256(src).hexdigest()==BASE
    d=bytearray(src)
    # Scope the location edit to the two-line arrival banner. All other
    # entries, English top titles, field menus and regional map names stay.
    assert unpack_from('<I',src,ARRIVAL_LITERAL)[0]==0x08fc78bc
    area=bytearray(src[0xfc78bc:0xfc78bc+87*12])
    assert unpack_from('<I',area,3*12)[0]==0x08280984
    caption=(*(0xa4+ord(c)-65 for c in 'MIDDLESOUTH'),0xffff)
    assert len(caption)==12 and unpack_from('<H',src,0x280984+22)[0]==0xffff
    pack_into('<I',area,3*12,ROM+BANNER_TEXT)
    store(d,BANNER_TABLE,area)
    store(d,BANNER_TEXT,pack('<12H',*caption))
    pack_into('<I',d,ARRIVAL_LITERAL,ROM+BANNER_TABLE)

    font=ImageFont.truetype(str(font_file),12)
    bank={}
    from functools import lru_cache
    from collections import Counter
    freq=Counter(y[i:j] for _,_,_,lines in RECORDS for y in lines
                 for i in range(len(y)) for j in range(i+1,min(len(y),i+5)+1))
    @lru_cache(None)
    def graphic(s):
        l,t,r,b=font.getbbox(s,anchor='ls')
        w=(4 if s==' ' else r-min(0,l)+2)
        if not 1<=w<=16: return None
        im=Image.new('L',(w,16))
        ImageDraw.Draw(im).text((1-min(0,l),9),s,255,font=font,anchor='ls')
        ink=im.point(lambda p:255 if p>=108 else 0)
        colored=Image.new('L',im.size)
        colored.paste(1,(0,0,w,16),ink.filter(ImageFilter.MaxFilter(3)))
        colored.paste(15,(0,0,w,16),ink)
        return colored.crop((0,0,16,16)).tobytes(),w
    def chunks(s,slots):
        @lru_cache(None)
        def divide(i,n):
            if i==len(s):return 0,()
            if n==0:return None
            opts=[]
            for j in range(i+1,min(len(s),i+5)+1):
                g=graphic(s[i:j])
                if g is None:continue
                suffix=divide(j,n-1)
                if suffix is not None:
                    cost=0.15 if g in bank else 1/max(1,freq[s[i:j]])
                    opts.append((cost+suffix[0],(g,)+suffix[1]))
            return min(opts,key=lambda x:x[0],default=None)
        result=divide(0,slots)
        if result is None:
            l,t,r,b=font.getbbox(s,anchor='ls')
            w=r-min(0,l)+2
            assert w<=16*slots,(s,w,slots)
            im=Image.new('L',(w,16))
            ImageDraw.Draw(im).text((1-min(0,l),9),s,255,font=font,anchor='ls')
            ink=im.point(lambda p:255 if p>=108 else 0)
            canvas=Image.new('L',(w,16))
            canvas.paste(1,(0,0,w,16),ink.filter(ImageFilter.MaxFilter(3)))
            canvas.paste(15,(0,0,w,16),ink)
            seq=tuple((canvas.crop((x,0,x+16,16)).tobytes(),min(16,w-x)) for x in range(0,w,16))
        else:
            seq=result[1]
        assert sum(g[1] for g in seq)<=115,(s,seq)
        out=[]
        for key in seq:
            if key not in bank: bank[key]=FIRST+len(bank)
            out.append(bank[key])

        # Use the stock transparent cell; a custom zero-advance sprite can
        # overlap other glyphs in this renderer.
        return out+[0]*(slots-len(out))

    dst=DIARY_POOL
    for old,refs,original_size,lines in RECORDS:
        assert unpack_from('<H',src,old+2*(original_size-1))[0]==0xffff
        # Native scroll wraps after seven cells, independent of pixel width.
        # Preserve these implicit wraps and the exact positions of break tokens.
        original=unpack_from('<'+'H'*original_size,src,old)
        words=[]; slots=0; texts=iter(lines)
        for word in original:
            if word in (0xfffd,0xffff):
                if slots:
                    words.extend(chunks(next(texts),slots)); slots=0
                words.append(word)
            else:
                assert word<=0xff
                slots+=1
                if slots==7:
                    words.extend(chunks(next(texts),slots)); slots=0
        assert next(texts,None) is None,(old,words)
        assert len(words)==original_size<=92,(old,len(words)) # 030060c0 scratch buffer
        payload=pack('<'+'H'*len(words),*words)
        store(d,dst,payload)
        for ref in refs:
            assert unpack_from('<I',src,ref)[0]==ROM+old
            pack_into('<I',d,ref,ROM+dst)
        dst+=len(payload)

    # Reuse the expanded seven theme glyph banks. Preserve every existing
    # glyph and width. Theme 0 is not a scrolling diary theme.
    for theme in range(1,8):
        ref=THEMES+16*theme
        desc,gfx,pal,width=[x-ROM for x in unpack_from('<4I',src,ref)]
        assert width-desc==FIRST*20 and gfx-width==FIRST
        old_length=unpack_from('<H',src,gfx)[0]
        stock=bytearray(src[gfx+2:gfx+2+old_length])
        cache={}
        for i in range(0,len(stock),32):cache.setdefault(bytes(stock[i:i+32]),i//32)
        newdesc=bytearray(src[desc:width])
        newwidth=bytearray(src[width:gfx])
        original=bytes(newdesc[:20]);assert original[12:]==bytes(8)
        for (raw,w),code in bank.items():
            assert len(newdesc)==code*20
            ids=[]
            for tile in tiles(Image.frombytes('L',(16,16),raw)):
                if tile not in cache:
                    cache[tile]=len(stock)//32
                    stock.extend(tile)
                ids.append(cache[tile])
            newdesc.extend(original[:12]+pack('<4H',*ids))
            newwidth.append(w)
        assert len(stock)<=0xffe0,(theme,hex(len(stock)))
        payload=newdesc+newwidth+pack('<H',len(stock))+stock
        assert len(payload)<STRIDE,(theme,hex(len(payload)))
        dst=FONT_POOL+(theme-1)*STRIDE
        store(d,dst,payload)
        pack_into('<4I',d,ref,ROM+dst,ROM+dst+len(newdesc)+len(newwidth),ROM+pal,ROM+dst+len(newdesc))
    return d

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--font',required=True,type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes(),a.font)
    with a.output.open('xb') as f:f.write(patched)
