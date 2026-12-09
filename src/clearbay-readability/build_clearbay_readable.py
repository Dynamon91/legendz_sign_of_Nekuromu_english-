"""Re-letter Clearbay's clue, plus three adjacent quest report pages."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from, pack
from letters import panel

INPUTS={
    'dd9f324e9d1b5357c769a2e850c6b6da534cf4644ddaa4b952170f671aecfd38',
    '1cfef8108a3f9fe1f5c50d5d393b9e40ba1ab3c50650ade2898f1afcbf957640',
}
ROM=0x08000000
REF=0xfd3464
BANK=0x18c4000
BANK_LIMIT=0x18c6000
ATLAS=(0x1c00000,0x1e00000)
FIRST=0x9c00
END=0xa000
AFTER=(
    (0xfd1c9c,0x179e880,"New quest site found!",""),
    (0xfd1ca4,0x179e8c4,"Send them there","on their next quest."),
    (0xfd1cac,0x179e90c,"Nicely done!","Keep it up!"),
)

def patch(src,fontpath):
    assert sha256(src).hexdigest() in INPUTS, 'Expected Clearbay Clue English Preview'
    out=bytearray(src)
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
        if not s:
            return [0]*n
        codes=[]
        for pair in panel(s,n,fontpath,size=13):
            if pair[0]==b'\x33'*48:
                codes.append(0)
                continue
            if pair not in slots:
                i=FIRST+len(slots)
                assert i<END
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
    def add(ref,old,s1,s2):
        nonlocal p
        shape=read(old)
        assert shape.count(0xfffd)==1 and max(shape)==0xfffd
        n=shape.index(0xfffd)
        n2=len(shape)-n-1
        assert 1<=n<=17 and 1<=n2<=17
        words=line(s1,n)+[0xfffd]+line(s2,n2)+[0xffff]
        assert len(words)==len(shape)+1
        data=pack('<'+'H'*len(words),*words)
        assert p+len(data)<BANK_LIMIT
        write(p,data);point(ref,old,p);p+=len(data)

    rows=Path(__file__).with_name('clearbay.tsv').read_text(encoding='utf-8').splitlines()
    assert len(rows)==23
    for i,row in enumerate(rows):
        j,first,second=row.split('\t')
        native=int(j,16)
        ref=REF+4*i
        old=u32(ref)-ROM
        assert 0x18c0000<=old<0x18c2000
        assert len(read(old))==len(read(native))
        add(ref,old,first,second)
    for ref,old,s1,s2 in AFTER:add(ref,old,s1,s2)
    return out

if __name__=='__main__':
    a=ArgumentParser(description=__doc__)
    a.add_argument('source',type=Path);a.add_argument('output',type=Path)
    a.add_argument('--font',required=True,type=Path)
    p=a.parse_args()
    patched=patch(p.source.read_bytes(),p.font)
    with p.output.open('xb') as f:f.write(patched)
