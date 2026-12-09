"""Translate Triton's Clearbay clue and the associated Guide pages."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from, pack
from PIL import Image,ImageDraw,ImageFilter,ImageFont

INPUTS={
    '6501bb11527685c5ace0650945974e81b42c9982d4f1e41fe688bba817f35053',
    'ac43b29d301e23e5705a4e2257c326437c38a67244276fccc6427a702bf919a3',
}
ROM=0x08000000
REF=0xfd3464
BANK=0x18c0000
ATLAS=(0x1c00000,0x1e00000)
FIRST=0x9800
END=0xa000
NAME_REF=0xf356c
ORIGINAL_NAMES=0x3c9b20
ENGLISH_NAMES=0x1784000
TRITON=27
CLONE=0x18c2000
CLONE_SIZE=0x19e0

def patch(src,fontpath):
    assert sha256(src).hexdigest() in INPUTS, 'Expected Auto-Quest Readability Hotfix'
    out=bytearray(src)
    font=ImageFont.truetype(str(fontpath),12)
    slots={}
    p=BANK
    def u32(o):return unpack_from('<I',src,o)[0]
    def write(o,raw):
        assert src[o:o+len(raw)]==b'\xff'*len(raw),hex(o)
        out[o:o+len(raw)]=raw
    def point(r,old,new):
        assert u32(r)==ROM+old,(hex(r),hex(u32(r)))
        pack_into('<I',out,r,ROM+new)
    def line(s,n):
        l,t,r,b=font.getbbox(s,anchor='ls')
        assert b-t<=12,(s,b-t)
        w=r-min(0,l)+3
        assert w*85<=n*8*100,(s,w,n*8)
        row=Image.new('L',(w,12))
        ImageDraw.Draw(row).text((1-min(0,l),(12-(b-t))//2-t),s,255,font=font,anchor='ls')
        if w>n*8:
            row=row.resize((n*8,12),Image.Resampling.LANCZOS)
        m=Image.new('L',(n*8,12));m.paste(row,(0,0))
        m=m.point(lambda v:255 if v>=108 else 0)
        assert not m.getbbox() or m.getbbox()[1]>=0
        ink=Image.new('L',m.size)
        ink.paste(1,(0,0,*ink.size),m.filter(ImageFilter.MaxFilter(3)))
        ink.paste(2,(0,0,*ink.size),m)
        codes=[]
        for x in range(0,n*8,8):
            b=ink.crop((x,0,x+8,12)).tobytes()
            raw=bytes(a|(h<<4) for a,h in zip(b[::2],b[1::2]))
            if not any(raw):
                codes.append(0)
                continue
            if raw not in slots:
                i=FIRST+len(slots)
                assert i<END
                slots[raw]=i
                # Dialogue uses an opaque panel color in its normal font.
                # Zero is transparent only for the alternate font.
                cmap=(3,6,2)
                opaque=bytes(cmap[v&15] | (cmap[v>>4]<<4) for v in raw)
                write(ATLAS[0]+48*i,opaque)
                write(ATLAS[1]+48*i,raw)
            codes.append(slots[raw])
        return codes

    rows=Path(__file__).with_name('clearbay.tsv').read_text(encoding='utf-8').splitlines()
    assert len(rows)==23
    for i,row in enumerate(rows):
        j,first,second=row.split('\t')
        native=int(j,16)
        o=native
        old=[]
        while (v:=unpack_from('<H',src,o)[0])!=0xffff:
            assert o-native<=100
            old.append(v);o+=2
        assert old.count(0xfffd)==1 and max(old)==0xfffd
        n=old.index(0xfffd)
        n2=len(old)-n-1
        assert 1<=n<=17 and 1<=n2<=17
        words=line(first,n)+[0xfffd]+line(second,n2)+[0xffff]
        assert len(words)==len(old)+1
        data=pack('<'+'H'*len(words),*words)
        assert p+len(data)<CLONE
        write(p,data);point(REF+4*i,native,p);p+=len(data)

    # This distinct native Auto-Quest portrait renderer uses a stock nameplate
    # table. Localize only Triton, and copy every other field verbatim.
    write(CLONE,src[ORIGINAL_NAMES:ORIGINAL_NAMES+CLONE_SIZE])
    offset=TRITON*28+4
    assert u32(ORIGINAL_NAMES+offset)==0x083c869c
    triton=u32(ENGLISH_NAMES+offset)
    expect=pack('<7H',0xb7,0x2e6,0x2dd,0x2e8,0x2e3,0x2e2,0xffff)
    assert src[triton-ROM:triton-ROM+len(expect)]==expect
    pack_into('<I',out,CLONE+offset,triton)
    point(NAME_REF,ORIGINAL_NAMES,CLONE)
    return out

if __name__=='__main__':
    a=ArgumentParser(description=__doc__)
    a.add_argument('source',type=Path);a.add_argument('output',type=Path)
    a.add_argument('--font',required=True,type=Path)
    p=a.parse_args()
    patched=patch(p.source.read_bytes(),p.font)
    with p.output.open('xb') as f:f.write(patched)
