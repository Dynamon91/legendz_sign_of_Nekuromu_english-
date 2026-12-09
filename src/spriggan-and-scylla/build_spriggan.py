"""Translate Spriggan’s request and the Scylla encounter."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from, pack
from letters import panel

INPUTS={
    '68346cf921725ae540b7b157f60696886a72719e5a8b210724ba02053bb224ee',
    'd3f7de329f922a181ed7def36d5e665556de5bc78428af93ea3cb0f28bf62571',
}
ROM=0x08000000
BANK=0x18ce000
BANK_LIMIT=0x18d0000
ATLAS=(0x1c00000,0x1e00000)
FIRST=0xa91f
END=0xaaaa
NAME=0xffec

def patch(src,fontpath):
    assert sha256(src).hexdigest() in INPUTS, 'Expected Pearl Dialogue Text Hotfix'
    out=bytearray(src)
    slots={tuple(src[a+i*48:a+(i+1)*48] for a in ATLAS):i
           for i in range(0xa400,FIRST)}
    next_slot=FIRST
    p=BANK
    assert unpack_from('<2I',src,0xfcf69c)==tuple(ROM+a for a in ATLAS)
    assert src[0xc1124:0xc1128]==bytes.fromhex('0001c046')
    def write(o,raw):
        assert len(raw) and src[o:o+len(raw)]==b'\xff'*len(raw),hex(o)
        out[o:o+len(raw)]=raw
    def line(s,n):
        nonlocal next_slot
        if not s:
            return [0]*n
        codes=[]
        for pair in panel(s,n,fontpath,size=13):
            if pair[0]==b'\x33'*48:
                codes.append(0)
                continue
            if pair not in slots:
                i=next_slot
                next_slot+=1
                assert i<END and (i+1)*48<=0x200000
                slots[pair]=i
                for a, raw in zip(ATLAS,pair):
                    write(a+48*i,raw)
            codes.append(slots[pair])
        return codes
    def read(o):
        read=[]
        while (v:=unpack_from('<H',src,o+2*len(read))[0])!=0xffff:
            read.append(v)
            assert len(read)<=46
        return read
    def convert(s,old):
        assert len(old)<=17
        if NAME not in old:
            assert '{' not in s and max(old)<0xff00
            return line(s,len(old))
        assert old.count(NAME)==1 and s.count('{ffec}')==1
        assert len(old)+7<=17, "Nickname must fit in the original line"
        i=old.index(NAME)
        a,b=s.split('{ffec}')
        # A leading name followed by English gains one blank cell.
        # The token still expands to the actual in-game nickname.
        sep=int(bool(b))
        return line(a,i)+[NAME]+[0]*sep+line(b,len(old)-i-1-sep)
    rows=Path(__file__).with_name('spriggan.tsv').read_text(encoding='utf-8').splitlines()
    assert len(rows)==56
    for i,row in enumerate(rows):
        j,first,second=row.split('\t')
        ref=0xfd3724+i*4
        native=int(j,16)
        assert unpack_from('<I',src,ref)[0]==ROM+native
        shape=read(native)
        assert shape.count(0xfffd)==1 and max(shape)==0xfffd
        n=shape.index(0xfffd)
        words=convert(first,shape[:n])+[0xfffd]+convert(second,shape[n+1:])+[0xffff]
        assert len(words)==len(shape)+1
        assert [x for x in words[:-1] if x>=0xff00]==[x for x in shape if x>=0xff00]
        data=pack('<'+'H'*len(words),*words)
        assert p+len(data)<BANK_LIMIT
        write(p,data);pack_into('<I',out,ref,ROM+p);p+=len(data)
    # These are the cloned Auto-Quest name pointers, not the global names.
    # Preserve the original sprite counts and advances, as they affect timing.
    gfx,desc=0x1100000,0x1020000
    assert unpack_from('<I',src,0xf356c)[0]==ROM+0x18c2000
    assert unpack_from('<I',src,0xbd638)[0]==ROM+desc
    assert unpack_from('<I',src,0xbd63c)[0]==ROM+gfx
    length=unpack_from('<H',src,gfx)[0]
    assert length==0x4f00
    code=0x30b
    for ptr,old,name,count,size in (
        (0x18c2b64,0x3c8f08,'Spriggan',5,10),
        (0x18c2e58,0x3c91e4,'Scylla',4,11),
    ):
        assert unpack_from('<I',src,ptr)[0]==ROM+old
        assert len(read(old))==count
        name_codes=[]
        for _,raw in panel(name,count,fontpath,size=size):
            k=length//32
            write(gfx+2+length,bytes(16)+raw)
            length+=64
            hdr=src[desc+16:desc+16+12]
            write(desc+16*code,hdr+pack('<2H',k,k+1))
            name_codes.append(code)
            code+=1
        data=pack('<'+'H'*(count+1),*name_codes,0xffff)
        write(p,data);pack_into('<I',out,ptr,ROM+p);p+=len(data)
    assert p<BANK_LIMIT
    pack_into('<H',out,gfx,length)
    return out

if __name__=='__main__':
    a=ArgumentParser(description=__doc__)
    a.add_argument('source',type=Path);a.add_argument('output',type=Path)
    a.add_argument('--font',required=True,type=Path)
    p=a.parse_args()
    patched=patch(p.source.read_bytes(),p.font)
    with p.output.open('xb') as f:f.write(patched)
