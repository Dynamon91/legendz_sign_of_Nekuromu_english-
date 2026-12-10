"""Localize four Wind Lea diary entries traced in Ally’s first return."""
import argparse
from hashlib import sha256
from pathlib import Path
from struct import pack,pack_into,unpack_from
from PIL import Image,ImageDraw,ImageFilter,ImageFont

BASE='20fff8e4af645bc14056b05fb5e6df2e99556f4354543b913fc4aa3611da15fb'
ROM=0x08000000
THEMES=0xfc81d4
FIRST=0x4ae
STRIDE=0x20000
FONT_BANKS=tuple(0x1340000+STRIDE*i for i in range(7))
DIARY_POOL=0x12e8000
RECORDS=(
 (0x9ef3fa,(0xfd1ec4,),32,(
  'Places like this','have no','boss room,','so I got','a bit lost...')),
 (0x9efa12,(0xfd1f2c,),27,(
  'Then, right as','I said so,','the boss came','out of thin air!')),
 (0x9efebc,(0xfd1f78,),36,(
  'Phew!','I','pulled it off!',"That one's got",'the makings of','a fine rival.')),
 (0x9f02b4,(0xfd1fb0,),42,(
  'Phew!','Looks like','this quest','went great!','Hehe!',
  "I can't wait to",'go play again!')),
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
        # Previous expansions already append indexed art past the legacy
        # 16-bit count. Retain all referenced tiles, not just that count.
        max_id=max(max(unpack_from('<4H',src,desc+code*20+12))
                   for code in range(FIRST))
        art_length=max(old_length,32*(max_id+1))
        assert art_length <= STRIDE
        stock=bytearray(src[gfx+2:gfx+2+art_length])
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
        if len(newwidth) % 2:
            newdesc.extend(original)
            newwidth.append(src[width])
        assert (len(newdesc)+len(newwidth)) % 2 == 0
        # 080bce84 gives the descriptor and graphics base to 080abbcc.
        # 080abcae skips the legacy two-byte header; 080a1020 reads
        # individual 32-byte tiles using full unsigned halfword indices.
        # The old byte count remains intact. Appended tiles are addressed by
        # index, not loaded as part of a bulk copy. Do not truncate indices.
        assert len(stock)//32 <= 0x10000
        assert all(j < len(stock)//32 for o in range(0,len(newdesc),20)
                   for j in unpack_from('<4H',newdesc,o+12))
        payload=newdesc+newwidth+pack('<H',old_length)+stock
        assert len(payload)<STRIDE,(theme,hex(len(payload)))
        dst=FONT_BANKS[theme-1]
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
