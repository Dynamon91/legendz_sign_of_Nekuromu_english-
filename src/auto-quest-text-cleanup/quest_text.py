"""Fix missing dialogue punctuation and translate Auto-Quest ownership and health warnings."""
import argparse
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

from letters import panel

BASE='8eb3c747206eda6f443cccfb9f83c3df99774382085caa69543f373ef552fb96'
ATLAS=(0x1c00000,0x1e00000)
APOSTROPHE=0x2f4
FIRST_TILE=0x8a08
ROM=0x08000000
BACK=(
    0x17a0000,0x17a00bc,0x17a0216,0x17a02a4,0x17a02fc,
)
BACK_OLD=(0xac,0x2f4,0x2e1,0,0x2d6,0x2d5,0x2d7,0x2df,0x2f0)
PAGES=(
    (0x64a810,0x6336b0,29,12,"This Doll isn't","one you raised."),
    (0x64a818,0x6336ea,33,14,"Choose your Doll","for Auto-Quest."),
    (0x64a828,0x63372c,32,14,"This Soul Doll has","a Legendz at 0 HP."),
    (0x64a830,0x63376c,33,17,"It is too weak","to go on a quest."),
    (0x64a838,0x6337ae,33,15,"Restore its HP,","then try again."),
)

def glyphs(src,d,code,parts,blank=None):
    for a,data in zip(ATLAS,parts):
        o=a+code*48
        if blank is not None:
            assert src[o:o+48]==bytes([next(blank)])*48
        d[o:o+48]=data

def punctuation():
    # Two bright pixels with a descending tail. Same ink and down-shadow
    # indices as the adjacent period/comma, kept clear of the dialogue border.
    ink={(1,3),(2,3),(1,4),(2,4),(1,5)}
    shape=[]
    for bg,shadow in ((3,6),(0,1)):
        pix=[2 if (x,y) in ink else shadow if (x,y-1) in ink else bg
             for y in range(12) for x in range(8)]
        shape.append(bytes(a|(b<<4) for a,b in zip(pix[::2],pix[1::2])))
    return shape

def build(src,font):
    assert sha256(src).hexdigest()==BASE
    d=bytearray(src)
    # The character code was present in the script but blank in both banks.
    glyphs(src,d,APOSTROPHE,punctuation(),iter([0x33,0x00]))
    bank={}
    def line(s,n):
        out=[]
        for pair in panel(s,n,font,size=13):
            if pair[0]==b'\x33'*48:
                out.append(0)
                continue
            if pair not in bank:
                code=FIRST_TILE+len(bank)
                assert code<0x9000
                glyphs(src,d,code,pair,iter([255,255]))
                bank[pair]=code
            out.append(bank[pair])
        return out
    def words(addr,*items):
        pack_into('<'+'H'*len(items),d,addr,*items)
    # Only the standard greeting is tightened. Preserve the native 9-cell
    # advance, controls, page boundaries and variants with other punctuation.
    standard=[o for o in BACK if unpack_from('<9H',src,o)==BACK_OLD]
    assert standard==[0x17a0000,0x17a00bc,0x17a02a4]
    cells=line("I'm back!",len(BACK_OLD))
    for o in standard:
        words(o,*cells)
    # Replace the Japanese pages in place. Native table pointers, line
    # breaks, script sizes, choice state and checks stay unchanged.
    for ref,addr,total,break_before,top,bottom in PAGES:
        assert unpack_from('<I',src,ref)[0]==ROM+addr
        assert unpack_from('<H',src,addr+2*break_before)[0]==0xfffd
        assert unpack_from('<H',src,addr+2*(total-1))[0]==0xfffe
        words(addr,*line(top,break_before),0xfffd,*line(bottom,total-break_before-2),0xfffe)
    return d

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('output',type=Path)
    p.add_argument('--font',required=True,type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes(),str(a.font))
    with a.output.open('xb') as f:f.write(patched)
