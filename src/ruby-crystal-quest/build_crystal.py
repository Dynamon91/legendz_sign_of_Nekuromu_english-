"""Translate the Cloud Giant’s quest and Ruby Crystal instructions."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from, pack
from letters import panel

INPUTS={
    'bd14f6fb39183352f796293e2ae6441a98e9d40df141cc0add65dae08ccac7ba',
    'e03c9fec650926c205cf4a1f830d59d9e04740d8ec2fb1a3450bb8b2bc6226ba',
}
ROM=0x08000000
BANK=0x18d0800
BANK_LIMIT=0x18d2000
ATLAS=(0x1c00000,0x1e00000)
FIRST=0x89aa
END=0x9000
NAME=0xffec

def patch(src,fontpath):
    assert sha256(src).hexdigest() in INPUTS, 'Expected Gold Pit Mining English Preview'
    out=bytearray(src)
    slots={tuple(src[a+i*48:a+(i+1)*48] for a in ATLAS):i
           for i in range(0x8000,0xaaaa)
           if any(src[a+i*48:a+(i+1)*48]!=b"\xff"*48 for a in ATLAS)}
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
        assert len(old)<=18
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
    rows=Path(__file__).with_name('crystal.tsv').read_text(encoding='utf-8').splitlines()
    assert len(rows)==36
    for i,row in enumerate(rows):
        j,first,second=row.split('\t')
        ref=0xfd38b4+i*4
        native=int(j,16)
        assert unpack_from('<I',src,ref)[0]==ROM+native
        shape=read(native)
        if 0xfffd in shape:
            assert shape.count(0xfffd)==1 and max(shape)==0xfffd
            n=shape.index(0xfffd)
            words=convert(first,shape[:n])+[0xfffd]+convert(second,shape[n+1:])+[0xffff]
        else:
            assert not second
            words=convert(first,shape)+[0xffff]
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
    assert length==0x52c0
    code=0x31a
    for ptr,old,name,count,size in (
        (0x18c2250,0x3c85fc,'Cloud G.',5,11),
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
