#!/usr/bin/env python3
"""Localize HP Essence only in the native battle Found formatter."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack,pack_into,unpack_from

BASES={"3790568d5ed8c6ae8e3c31db24451a2c663ec88e2a38d8dd5ed670159d990653",
       "1af94d1983bf141c2e0d9020376012949bff52cca0b71d6d2bc38440eacf0dca"}
ROM=0x08000000
ENTRY,PRIOR=0x108d04,0x09e9a281
HOOK,ROW,TEXT=0x1e9a340,0x1e9a370,0x1e9a388
ITEM_ROW=0x151d3d4
BATTLE_FOUND=0x083371ba

def build(src):
    if sha256(src).hexdigest() not in BASES:
        raise ValueError("Expected the pinned Phoenix lab build or its caption variant.")
    assert unpack_from("<I",src,ENTRY)==(PRIOR,)
    assert src[ITEM_ROW:ITEM_ROW+20].hex()=="c2ae1d08ceae1d08f6ae1d0880002c0108000000"
    assert src[BATTLE_FOUND-ROM:BATTLE_FOUND-ROM+12].hex()=="a001a101a201a301efffffff"
    d,g,_,w=(n-ROM for n in unpack_from("<4I",src,0xfc81d4))
    assert (d,g,w)==(0x1731000,0x1720000,0x2cff42)
    out=bytearray(src)
    def fresh(addr,data):
        assert src[addr:addr+len(data)]==b"\xff"*len(data)
        out[addr:addr+len(data)]=data
    def glyph(c):
        return src[d+20*c:d+20*(c+1)]
    converted=(0x35e,0x348,0x345,0x347,0x372,0x372,0x34c,0x350,0x35c,0x34c)
    donor=lambda c:0 if c==" " else 0xa4+ord(c)-65 if c.isupper() else 0x2d5+ord(c)-97
    for ch,code in zip("HP Essence",converted,strict=True):
        if ch=="H":
            data=glyph(donor(ch))
            advance=0
            for q,j in enumerate(unpack_from("<4H",data,12)):
                for i,byte in enumerate(src[g+2+32*j:g+2+32*j+32]):
                    if byte:
                        advance=max(advance,8*(q%2)+2*(i%4)+(2 if byte>>4 else 1))
            assert 4<=advance<=16
            fresh(d+20*code,data)
            out[w+code]=min(advance+1,16)
        else:
            assert glyph(code)==glyph(donor(ch))
    assert sum(out[w+c] for c in converted)<=115
    fresh(TEXT,pack("<11H",*converted,0xffff))
    fresh(ROW,pack("<I",ROM+TEXT)+src[ITEM_ROW+4:ITEM_ROW+20])
    # Match item 49 and the original battle Found stream only.
    words=(0x2831,0xd105,0x4641,0x4a03,0x4291,0xd101,0x4802,0x4770,0x4b02,0x4718)
    fresh(HOOK,pack("<10HIII",*words,BATTLE_FOUND,ROM+ROW,PRIOR))
    pack_into("<I",out,ENTRY,ROM+HOOK+1)
    return bytes(out)

if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open("xb") as f: f.write(patched)
    print(sha256(patched).hexdigest())
