#!/usr/bin/env python3
"""Clean two arrival labels, Wasteland, and four native Dwarf battle drops."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from

BASE='9d55110f57ad0bfe72f039b5fcbb2a5616cce6a11ad5620d249a21f6ea3945fd'
ROM=0x08000000
ENTRY=0x108d04
OLD=0x09e99901
HOOK=0x1e995c0
ROW=0x1e995e0
TEXT=0x1e96600

def build(source):
    if sha256(source).hexdigest()!=BASE:
        raise ValueError('Expected the verified Nezad investigation development ROM.')
    out=bytearray(source)

    def check(ok,what):
        if not ok:
            raise ValueError('Unexpected '+what)
    def allocate(at,data):
        check(source[at:at+len(data)]==b'\xff'*len(data),
              f'nonempty reservation at {at:#x}')
        out[at:at+len(data)]=data

    check(unpack_from('<I',source,0xbe030)==(0x098d1800,),'arrival table')
    for index, row, english in (
            (15,(0x08280b70,0x082803f4,0x08280b84),'KALAHARI WEST'),
            (82,(0x08281682,0x082808aa,0x08281692),'DESERT PATH')):
        address=0x18d1800+12*index
        check(unpack_from('<3I',source,address)==row, f'arrival row {index}')
        code=tuple(0 if c==' ' else 0xa4+ord(c)-65 for c in english)+(0xffff,)
        en=row[2]-ROM
        check(source[en-2:en]==b'\xff\xff' and
              unpack_from(f'<{len(code)}H',source,en)==code, f'arrival strings {index}')
        pack_into('<I',out,address,row[2]-2)

    check(unpack_from('<4I',source,0xfc9918)==(0x0833c9c6,0x0833ca80,0x0833cac8,0x0833caea),
          'Wasteland asset row')
    check(source[0x33ca80:0x33ca84]==b'\x20\x00\x24\x00' and
          unpack_from('<16H',source,0x33caa8)==(47,48,51,52,53,54,49,50,55,56,57,58,59,60,61,5)
          and source[0x33caec+5*32:0x33caec+6*32]==bytes(32),'Wasteland subtitle layout')
    pack_into('<16H',out,0x33caa8,*([5]*16))

    # These names already appear in the field inventory. Only the battle
    # Found ticker gets these names. Every other caller reaches the old chain.
    # Reuse the current recovery font's readable Latin bitmaps. These
    # descriptors and advance values are private to the new captions.
    d,g=(v-ROM for v in unpack_from('<2I',source,0xfc81d4))
    w=unpack_from('<I',source,0xfc81e0)[0]-ROM
    check((d,g,w)==(0x1731000,0x1720000,0x2cff42),'battle font set')
    glyph={}
    advances={}
    for i,c in enumerate(sorted(set('Stone CurePowerEarth CardSilver Stone')),0x345):
        code=0 if c==' ' else 0xa4+ord(c)-65 if c.isupper() else 0x2d5+ord(c)-97
        descriptor=source[d+20*code:d+20*(code+1)]
        check(descriptor[:12].hex()=='080008000000004000000000','source font descriptor')
        right=0
        for q,j in enumerate(unpack_from('<4H',descriptor,12)):
            start=g+2+32*j
            check(start+32<=d,'source font tile address')
            for pixel,v in enumerate(source[start:start+32]):
                if v&15:right=max(right,(pixel%4)*2+8*(q%2)+1)
                if v>>4:right=max(right,(pixel%4)*2+8*(q%2)+2)
        advance=5 if c==' ' else right+1
        check(1<=advance<=16,'battle alias width')
        allocate(d+20*i,descriptor)
        out[w+i]=advance
        glyph[c]=i
        advances[c]=advance
    check(all(sum(advances[c] for c in title)<=150 for title in ('Stone Cure','Power Stone','Earth Card','Silver Stone')),'reward label width')
    previous=OLD
    for item,label,original,native,stock,hook,row,location in (
            (15,'Stone Cure',0x151d12c,0x1da202,(0xe,7,6,0x15,5,0xc,0xffff),HOOK,ROW,TEXT),
            (36,'Power Stone',0x151d2d0,0x1da9da,(0x11,6,0x27,0x19,2,0xc,0xffff),
             0x1e99600,0x1e99620,0x1e96620),
            (25,'Earth Card',0x151d1f4,0x1da5c6,(57,2,17,25,87,193,143,0xffff),
             0x1e99640,0x1e99660,0x1e96640),
            (60,'Silver Stone',0x151d4b0,0x1db226,(93,122,144,193,94,101,193,127,0xffff),
             0x1e99680,0x1e996a0,0x1e96660)):
        check(unpack_from('<I',source,original)==(ROM+native,) and
              unpack_from(f'<{len(stock)}H',source,native)==stock, f'{label} stock record')
        allocate(location,pack(f'<{len(label)+1}H',*(glyph[c] for c in label),0xffff))
        allocate(row,pack('<I',ROM+location)+source[original+4:original+20])
        # cmp r0,#item; bne old; check r8 against the native Found context;
        # return the clone row or tail-call the previous hook. Native item
        # attributes, count, battle roll, and all other callers are unchanged.
        allocate(hook,pack('<10HIII',0x2800|item,0xd105,0x4641,0x4a03,0x4291,
                           0xd101,0x4802,0x4770,0x4b02,0x4718,0x083371ba,ROM+row,previous))
        previous=ROM+hook+1
    check(unpack_from('<I',source,ENTRY)==(OLD,),'item lookup hook')
    pack_into('<I',out,ENTRY,previous)
    return bytes(out)

if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
