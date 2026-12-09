"""Translate Capekeep’s bridge event and the Timber discovery."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from, pack
from letters import panel

INPUTS={
    '1a2df64a5846087004dae98b453be0b44433465b2c2d2f971d73eb32ec3ca14a',
    '03f2658d816d342981beecfbe165a03bd3fd19c9e001c152d45a31d3cdcb52b5',
}
ROM=0x08000000
REF=0xfd353c
BANK=0x18c8000
BANK_LIMIT=0x18ca000
ATLAS=(0x1c00000,0x1e00000)
FIRST=0xa400
END=0xaaa0
NAME=0xffec

def patch(src,fontpath):
    assert sha256(src).hexdigest() in INPUTS, 'Expected Surf Tor Monument English Preview'
    out=bytearray(src)
    slots={}
    p=BANK
    assert unpack_from('<2I',src,0xfcf69c)==tuple(ROM+a for a in ATLAS)
    assert src[0xc1124:0xc1128]==bytes.fromhex('0001c046')
    def write(o,raw):
        assert len(raw) and src[o:o+len(raw)]==b'\xff'*len(raw),hex(o)
        out[o:o+len(raw)]=raw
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
    rows=Path(__file__).with_name('yeti.tsv').read_text(encoding='utf-8').splitlines()
    assert len(rows)==47
    for i,row in enumerate(rows):
        j,first,second=row.split('\t')
        native=int(j,16)
        ref=REF+4*i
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
    # Same native nameplate reader as Triton; edit only the Yeti name in
    # the isolated clone. Reuse the established mixed-case English glyphs.
    assert unpack_from('<I',src,0xf356c)[0]==ROM+0x18c2000
    offset=0x3c9de0-0x3c9b20
    assert unpack_from('<I',src,0x18c2000+offset)[0]==0x083c8662
    en=unpack_from('<I',src,0x1784000+offset)[0]
    assert src[en-ROM:en-ROM+10]==pack('<5H',0xbc,0x2d9,0x2e8,0x2dd,0xffff)
    pack_into('<I',out,0x18c2000+offset,en)
    return out

if __name__=='__main__':
    a=ArgumentParser(description=__doc__)
    a.add_argument('source',type=Path);a.add_argument('output',type=Path)
    a.add_argument('--font',required=True,type=Path)
    p=a.parse_args()
    patched=patch(p.source.read_bytes(),p.font)
    with p.output.open('xb') as f:f.write(patched)
