"""Translate the Auto-Quest packing popup and clarify Surf Tor’s clue."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from
from letters import panel

INPUTS={
    '17c41fc1064a511cc775be57205952265ba207ca3126f551bb967d3f4fc541f3',
    '18a501cf12b3ae94f170be2be7390f05ad5d08df3d838cac2ab2a76ebd2237d1',
}
ROM=0x08000000
ATLAS=(0x1c00000,0x1e00000)
FIRST=0xaa85
END=0xaaaa
BRING=0x6237e2
CLUE=0xfd34e4
POOL=0x18cec00

def patch(src,fontpath):
    assert sha256(src).hexdigest() in INPUTS, 'Expected Carbuncle and Gold Pit English Preview'
    out=bytearray(src)
    slots={tuple(src[a+i*48:a+(i+1)*48] for a in ATLAS):i
           for i in range(0xa400,FIRST)}
    next_slot=FIRST
    assert unpack_from('<2I',src,0xfcf69c)==tuple(ROM+a for a in ATLAS)
    assert unpack_from('<I',src,0xc52dc)[0]==ROM+BRING
    def line(s,n):
        nonlocal next_slot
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
                    off=a+48*i
                    assert src[off:off+48]==b'\xff'*48
                    out[off:off+48]=raw
            codes.append(slots[pair])
        return codes
    def read(o):
        data=[]
        while (v:=unpack_from('<H',src,o+2*len(data))[0])!=0xffff:
            data.append(v)
            assert len(data)<=42
        return data
    def write(o,w):
        data=w+[0xffff]
        pack_into('<'+'H'*len(data),out,o,*data)
    old=read(BRING)
    assert [i for i,w in enumerate(old) if w==0xfffd]==[7,15]
    assert len(old)==23
    # Keep seven cells per row and preserve the original choice anchors:
    # Yes from cell zero and No from cell four.
    new=line('Pack this',7)+[0xfffd]+line('item?',7)+[0xfffd]+line('Yes',3)+[0]+line('No',3)
    assert len(new)==len(old)
    write(BRING,new)
    pos=unpack_from('<I',src,CLUE)[0]-ROM
    assert 0x18c6000<=pos<0x18c8000
    old=read(pos)
    assert old.count(0xfffd)==1 and max(old)==0xfffd
    j=old.index(0xfffd)
    new=line('Pack the Pearl',j)+[0xfffd]+line('before you leave.',len(old)-j-1)
    assert len(new)==len(old) and src[POOL:POOL+2*(len(old)+1)]==b'\xff'*(2*(len(old)+1))
    write(POOL,new)
    pack_into('<I',out,CLUE,ROM+POOL)
    return out

if __name__=='__main__':
    a=ArgumentParser(description=__doc__)
    a.add_argument('source',type=Path);a.add_argument('output',type=Path)
    a.add_argument('--font',required=True,type=Path)
    p=a.parse_args()
    patched=patch(p.source.read_bytes(),p.font)
    with p.output.open('xb') as f:f.write(patched)
