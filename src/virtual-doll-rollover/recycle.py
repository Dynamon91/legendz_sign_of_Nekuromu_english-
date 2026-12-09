"""Experimental, conservative automatic reservation of a free DQM2 sector."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into

BASE='3f05c79e3d02761e77b3119790cd76bd0275e5955b0d28ae82409843c30d6692'
ORG=0x09801b00
HOOK=0x09800544
CONTINUE=0x09800548
NO_SPACE=0x098005c8

# Minimal ARMv4T encoder. Emission is fixed-width to avoid an external assembler.
AL,EQ,NE,HS,LO=14,0,1,2,3
class A32:
    def __init__(self):
        self.words=[];self.labels={};self.refs=[]
    def label(self,n): self.labels[n]=ORG+4*len(self.words)
    def raw(self,w):self.words.append(w)
    def br(self,target,c=AL,link=False):
        self.refs.append((len(self.words),target,'b'))
        self.raw(c<<28|0x0a000000|int(link)<<24)
    def lit(self,r,n):
        label=f'lit.{n:08x}'
        self.refs.append((len(self.words),label,'l'))
        self.raw(0xe59f0000|r<<12)
        consts.add(n)
    def dp(self,op,d,n,v,imm=False):
        if imm:
            for rot in range(16):
                a=((v<<(2*rot))|(v>>(32-2*rot)))&0xffffffff
                if a<256:break
            else:raise ValueError(v)
            v=rot<<8|a
        self.raw(0xe0000000|int(imm)<<25|op<<21|(int(op==10)<<20)|n<<16|d<<12|v)
    def mv(self,d,v): self.dp(13,d,0,v,True)
    def mov(self,d,r): self.dp(13,d,0,r)
    def add(self,d,n,v):self.dp(4,d,n,v,True)
    def cmp(self,n,v):self.dp(10,0,n,v,True)
    def cmpreg(self,n,r):self.dp(10,0,n,r)
    def byte(self,load,d,n,off=0,post=False):
        self.raw((0xe4c00000 if post else 0xe5c00000)|int(load)<<20|n<<16|d<<12|off)
    def finish(self):
        for v in sorted(consts):
            self.label(f'lit.{v:08x}');self.raw(v)
        for i,k,t in self.refs:
            dst=k if isinstance(k,int) else self.labels[k]
            d=dst-(ORG+4*i+8)
            if t=='b':
                assert d%4==0 and -0x2000000<=d<0x2000000
                self.words[i]|=(d//4)&0xffffff
            else:
                assert 0<=d<4096
                self.words[i]|=d
        return b''.join(x.to_bytes(4,'little') for x in self.words)

consts=set()
def payload():
    consts.clear()
    a=A32()
    B=a.br;L=a.label;R=a.raw;I=a.lit;M=a.mv;G=a.mov;U=a.add;C=a.cmp;Q=a.cmpreg
    def rd(d,n,o=0,post=False):a.byte(True,d,n,o,post)
    def wr(d,n,o=0,post=False):a.byte(False,d,n,o,post)
    # Enter from original full journal path, bank 1 and interrupts off.
    # Preserve the surrounding writer's registers and its current pending key.
    R(0xe92d5ffe) # push r1-r12,lr
    R(0xe24dd008) # sub sp,sp,#8: record key scratch
    I(5,0x0e00b000)
    L('sector')
    G(6,5); M(7,16)
    L('record')
    for off,value in enumerate(b'DQM\x02'):
        rd(0,6,off);C(0,value);B('nextsector',NE)
    # Verify the record checksum prior to considering it stale.
    I(8,0x811c9dc5);I(10,0x01000193)
    U(11,6,4);U(12,6,140)
    L('hash')
    rd(0,11,1,True)
    a.dp(1,0,8,0)
    R(0xe0080a90) # mul r8,r0,r10
    Q(11,12);B('hash',LO)
    for k in range(4):
        rd(0,12,k)
        a.dp(0,11,8,255,True)
        Q(0,11);B('nextsector',NE)
        a.dp(13,8,0,8|8<<7|1<<5) # lsr r8,r8,#8
    U(11,6,144);U(12,6,256)
    L('tail')
    rd(0,11,1,True);C(0,255);B('nextsector',NE)
    Q(11,12);B('tail',LO)
    # Keep a matching pending key even if native save commit order changes.
    I(8,0x0203874c); U(11,6,4); M(12,8)
    L('pending')
    rd(0,11,1,True);rd(4,8,1,True);Q(0,4);B('copykey',NE)
    R(0xe25cc001);B('pending',NE)
    B('nextsector')
    L('copykey')
    for i in range(8):
        rd(0,6,4+i);wr(0,13,i)
    # Look for the key at any byte alignment outside the journal.
    M(0,0);B('bank',link=True)
    G(8,3);I(4,0x0e00fff9);B('contains',link=True)
    C(0,0);B('nextsector',NE)
    M(0,1);B('bank',link=True)
    G(8,3);I(4,0x0e00aff9);B('contains',link=True)
    C(0,0);B('nextsector',NE)
    I(8,0x0e00d000);I(4,0x0e00fff9);B('contains',link=True)
    C(0,0);B('nextsector',NE)
    U(6,6,256)
    R(0xe2577001) # subs r7,r7,#1
    B('record',NE)
    # Only now issue a sector erase in bank 1. Never erase the other sector.
    M(0,0xaa);wr(0,1)
    M(0,0x55);wr(0,2)
    M(0,0x80);wr(0,1)
    M(0,0xaa);wr(0,1)
    M(0,0x55);wr(0,2)
    M(0,0x30);wr(0,5)
    I(12,0x00200000)
    L('poll')
    rd(0,5);C(0,255);B('checkerase',EQ)
    R(0xe25cc001);B('poll',NE)
    M(0,0xf0);wr(0,3);B('fail')
    L('checkerase')
    G(6,5);U(7,5,0x1000)
    L('bytes')
    rd(0,6,1,True);C(0,255);B('fail',NE)
    Q(6,7);B('bytes',LO)
    R(0xe58d5018) # replace saved r5 with the new empty slot
    U(13,13,8); R(0xe8bd5ffe); B(CONTINUE)
    L('nextsector')
    M(0,1);B('bank',link=True)
    U(5,5,0x1000);I(0,0x0e00d000);Q(5,0);B('sector',LO)
    L('fail')
    U(13,13,8);R(0xe8bd5ffe);B(NO_SPACE)
    L('bank')
    M(12,0xaa);wr(12,1)
    M(12,0x55);wr(12,2)
    M(12,0xb0);wr(12,1)
    wr(0,3);R(0xe12fff1e)
    L('contains')
    R(0xe52de004) # save return address; r14 is a compare scratch
    rd(12,13,4)
    L('scan')
    rd(0,8);Q(0,12);B('step',NE)
    G(11,8);U(10,13,4);M(0,8)
    L('match')
    rd(12,11,1,True);rd(14,10,1,True)
    Q(12,14); B('nomatch',NE)
    R(0xe2500001);B('match',NE)
    M(0,1);B('leave')
    L('nomatch')
    rd(12,13,4)
    L('step')
    U(8,8,1);Q(8,4);B('scan',LO)
    M(0,0)
    L('leave')
    R(0xe49df004) # restore the return address into pc
    return a.finish()

def patch(src):
    assert sha256(src).hexdigest()==BASE
    d=bytearray(src)
    q=payload(); pos=ORG-0x08000000
    assert len(q)<0x600 and d[pos:pos+len(q)]==b'\xff'*len(q)
    d[pos:pos+len(q)]=q
    h=HOOK-0x08000000
    assert d[h:h+4].hex()=='1f0000ea'
    pack_into('<I',d,h,0xea000000|((ORG-HOOK-8)//4&0xffffff))
    return d

if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    opt=p.parse_args()
    with opt.output.open('xb') as f:f.write(patch(opt.source.read_bytes()))
