#!/usr/bin/env python3
"""Localize the native Salamand Clear Mind reward ticker only."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from

BASES={
    '50418d46d09ee01f02c29322834c8fc6dbde274aaf69222c7bd95db159d9d83d',
    'edcb650f76875442ece0b5a0c50abfd4cfaa5c17d3444245c875212a344edd9b',
}
ROM, ENTRY, PRIOR = 0x08000000, 0x108d04, 0x09e99dc1
HOOK, ROW, TEXT = 0x1e99e30, 0x1e99e60, 0x1e99e78
ITEM_ROW, BATTLE_FOUND = 0x151d168, 0x083371ba

def build(source):
    if sha256(source).hexdigest() not in BASES:
        raise ValueError('Expected the verified campaign ancestor.')
    assert unpack_from('<I',source,ENTRY)==(PRIOR,)
    assert source[ITEM_ROW:ITEM_ROW+20].hex()=='10a31d0820a31d084aa31d0840000a0004000000'
    assert source[BATTLE_FOUND-ROM:BATTLE_FOUND-ROM+12].hex()=='a001a101a201a301efffffff'
    desc,gfx,_,width=(n-ROM for n in unpack_from('<4I',source,0xfc81d4))
    assert (desc,gfx,width)==(0x1731000,0x1720000,0x2cff42)
    out=bytearray(source)
    def fresh(addr, data):
        if source[addr:addr+len(data)]!=b'\xff'*len(data):
            raise ValueError(f'Busy patch reservation at {addr:#x}')
        out[addr:addr+len(data)]=data
    codes=(0x346,0x34f,0x34c,0x34a,0x352,0x345,0x357,0x34e,0x350,0x34b)
    def donor(c):
        return 0 if c==' ' else 0xa4+ord(c)-65 if c.isupper() else 0x2d5+ord(c)-97
    def glyph(code):
        return source[desc+20*code:desc+20*(code+1)]
    for c,code in zip('Clear Mind',codes,strict=True):
        if c!='M':
            assert glyph(code)==glyph(donor(c))
            continue
        data=glyph(donor(c))
        advance=0
        for q,j in enumerate(unpack_from('<4H',data,12)):
            for i,b in enumerate(source[gfx+2+32*j:gfx+2+32*j+32]):
                if b:
                    advance=max(advance,8*(q%2)+2*(i%4)+(2 if b>>4 else 1))
        assert 4<=advance<=16
        fresh(desc+20*code,data)
        out[width+code]=min(16,advance+1)
    assert sum(out[width+i] for i in codes)<115
    fresh(TEXT,pack('<11H',*codes,0xffff))
    fresh(ROW,pack('<I',ROM+TEXT)+source[ITEM_ROW+4:ITEM_ROW+20])
    # Match item 18 and the verified native battle Found formatter only.
    # Otherwise call the existing field/chest and battle hook chain.
    words=(0x2812,0xd105,0x4641,0x4a03,0x4291,0xd101,0x4802,0x4770,0x4b02,0x4718)
    fresh(HOOK,pack('<10HIII',*words,BATTLE_FOUND,ROM+ROW,PRIOR))
    pack_into('<I',out,ENTRY,ROM+HOOK+1)
    return bytes(out)

if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path);a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
