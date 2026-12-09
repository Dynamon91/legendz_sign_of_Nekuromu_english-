"""Translate Dirge Mt’s memorial and the Vampire’s Emerald Pearl clues."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from, pack
from letters import panel

INPUTS={
    '43ded316f99a9c2efbbfd00600b59983af268dacfbcea37fe590d40d2b9057c3',
    '2153fe44ae6d75291bd49ac84a9566b27abe21824b493a0ffa9ceca3cf7d5d52',
}
ROM=0x08000000
REF=0xfd35f8
BANK=0x18ca000
BANK_LIMIT=0x18cc000
ATLAS=(0x1c00000,0x1e00000)
FIRST=0xa600
END=0xaaa0
NAME=0xffec

def patch(src,fontpath):
    assert sha256(src).hexdigest() in INPUTS, 'Expected Capekeep Bridge English Preview'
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
    rows=Path(__file__).with_name('pearl_clues.tsv').read_text(encoding='utf-8').splitlines()
    assert len(rows)==46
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
    # Keep the native nameplate cell count. Using one sprite per Latin
    # character adds two iterations for Peryton, changing a level-up roll.
    # Compact both full names into fonts that consume the original slots.
    assert unpack_from('<I',src,0xf356c)[0]==ROM+0x18c2000
    assert unpack_from('<I',src,0xbd638)[0]==ROM+0x1020000
    assert unpack_from('<I',src,0xbd63c)[0]==ROM+0x1100000
    gfx=0x1100000
    desc=0x1020000
    length=unpack_from('<H',src,gfx)[0]
    assert length==0x4c40
    code=0x300
    for stock, old, letters,count in (
        (0x3c9d54, 0x083c85da, 'Peryton',5),
        (0x3ca4fc, 0x083c8d90, 'Vampire',6),
    ):
        offset=stock-0x3c9b20
        assert unpack_from('<I',src,0x18c2000+offset)[0]==old
        assert len(read(old-ROM))==count
        name_codes=[]
        for _,raw in panel(letters,count,fontpath,size=11):
            assert len(raw)==48
            # 8x16 OBJ format: four transparent rows, then 12 rows of ink.
            # Keep each descriptor's size, advance, palette mode and two tiles.
            k=length//32
            write(gfx+2+length,bytes(16)+raw)
            length+=64
            hdr=src[desc+16:desc+16+12]
            write(desc+16*code,hdr+pack('<2H',k,k+1))
            name_codes.append(code);code+=1
        assert len(name_codes)==count
        raw=pack('<'+'H'*(count+1),*name_codes,0xffff)
        write(p,raw)
        pack_into('<I',out,0x18c2000+offset,ROM+p)
        p+=len(raw);assert p<BANK_LIMIT
    pack_into('<H',out,gfx,length)
    return out

if __name__=='__main__':
    a=ArgumentParser(description=__doc__)
    a.add_argument('source',type=Path);a.add_argument('output',type=Path)
    a.add_argument('--font',required=True,type=Path)
    p=a.parse_args()
    patched=patch(p.source.read_bytes(),p.font)
    with p.output.open('xb') as f:f.write(patched)
