#!/usr/bin/env python3
"""Localize the native two-line Battle Items Help overlay, preserving item effects."""
from __future__ import annotations

from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack,pack_into,unpack_from
from PIL import Image,ImageDraw,ImageFont

BASE_HASH='7851542ecee171006dfc0851e936ddf586cafb05e72ab9bbce1a1f23ebbe3092'
TABLE_HASH='c8b0622d55e0fffa03d13be3beb0f9d7e6312285944baee88f02fc14842892c1'
ROM=0x08000000
REF=0xb3ff0
NATIVE=0x1ddd90
FIELD=0x1706800
FIELD_REF=0xc3af0
ITEM_COUNT=64
ROW=20
TABLE=0x1fa1000
LABELS=0x1fa1600
LABELS_END=0x1fa2000
BANKS=((0x1c00000,(3,6,2)),(0x1e00000,(0,1,2)))
BANK_REFS=(0xfcf69c,0xfcf6a0)
START_GLYPH=0x3e7d
END_GLYPH=0x4000
LINE_CELLS=10
PLACEHOLDERS={0,54,55,56,63}

# Field Help uses three packed lines for these entries. Battle Help
# paints only two; shorter wording preserves the effect and targeting.
CONDENSED={
 4:('Restores 30% HP','to equipped allies'),
 5:('Restores 60% HP','to equipped allies'),
 6:('Fully heals all','equipped allies'),
 7:('Revives your team','with 50% HP'),
 8:('Revives your team','at full HP'),
 12:('Restores 10 Shift E','to one Legendz'),
 21:('Cures ailments on','equipped allies'),
 36:('Raises Attack','for the active ally'),
 37:('Raises Defense','for the active ally'),
 39:('Raises Magic Def','for the active ally'),
 41:('Raises crit rate','for the active ally'),
 42:('Raises accuracy','for the active ally'),
 43:('Flee from an','off-guard enemy'),
 47:('Grows Magic Def','for one Legendz'),
}


def require(ok, message):
    if not ok: raise ValueError(message)


def reflow_existing(src, at):
    """Read the field effect's compact glyph rows, not executable controls."""
    lines=[[]]
    for i in range(40):
        v=unpack_from('<H',src,at+2*i)[0]
        if v==0xffff:
            break
        if v==0xfffd:
            lines.append([])
        else:
            require(v==0 or 0x2a0<=v<0x1300,
                    f'Unexpected field help glyph {v:#x} at {at:#x}')
            lines[-1].append(v)
    else:
        raise ValueError(f'Unterminated field help at {at:#x}')
    require(1<=len(lines)<=3 and all(0<len(x)<=LINE_CELLS for x in lines),
            f'Unknown field help row width at {at:#x}.')
    return lines


def build(src, font_path, verify_hash=True):
    if verify_hash: require(sha256(src).hexdigest()==BASE_HASH,'Unexpected Legendz checkpoint.')
    get=lambda pos:unpack_from('<I',src,pos)[0]
    table_size=ITEM_COUNT*ROW
    native=src[NATIVE:NATIVE+table_size]
    require(sha256(native).hexdigest()==TABLE_HASH,'Unverified native item table.')
    require(get(REF)==ROM+NATIVE and get(FIELD_REF)==ROM+FIELD,
            'Help or field item reference changed.')
    require(tuple(get(p)-ROM for p in BANK_REFS)==tuple(p for p,_ in BANKS),
            'Unexpected rendering banks.')
    require(src[TABLE:LABELS_END]==b'\xff'*(LABELS_END-TABLE),
            'Battle Help section is not free.')
    out=bytearray(src)
    table=bytearray(native)
    cursor=LABELS
    mark=START_GLYPH
    cache={}
    checked_condensed=set()
    fonts=[ImageFont.truetype(str(font_path),n) for n in (9,8)]
    def packed(s):
        nonlocal mark
        if s in cache:return cache[s]
        for font in fonts:
            l,t,r,b=font.getbbox(s,anchor='ls')
            width=max(r,round(font.getlength(s)))-min(0,l)+2
            if width<=LINE_CELLS*8 and b-t<=9:break
        else:raise ValueError(f'Battle Help line does not fit: {s!r}')
        cell_count=(width+7)//8
        mask=Image.new('L',(cell_count*8,12))
        ImageDraw.Draw(mask).text((1-min(l,0),9),s,255,font=font,anchor='ls')
        mask=mask.point(lambda x:255 if x>=108 else 0)
        box=mask.getbbox()
        require(bool(box) and box[0]>=1 and box[2]<mask.width and box[3]<12,
                f'Clipped Battle Help ink: {s!r}')
        shadow=Image.new('L',mask.size)
        shadow.paste(mask,(1,1))
        codes=list(range(mark,mark+cell_count))
        require(mark+cell_count<=END_GLYPH,'Battle Help glyph space exhausted.')
        for addr,(paper,shade,ink) in BANKS:
            canvas=Image.new('L',mask.size,paper)
            canvas.paste(shade,(0,0,*canvas.size),shadow)
            canvas.paste(ink,(0,0,*canvas.size),mask)
            for x,code in enumerate(codes):
                pix=canvas.crop((8*x,0,8*(x+1),12)).tobytes()
                where=addr+48*code
                require(src[where:where+48]==b'\xff'*48,f'Glyph {code:#x} already occupied.')
                out[where:where+48]=bytes(a|(b<<4) for a,b in zip(pix[::2],pix[1::2]))
        mark+=cell_count
        cache[s]=codes
        return codes
    count=0
    for i in range(ITEM_COUNT):
        if i in PLACEHOLDERS:
            continue
        rel=i*ROW
        # The field text and its semantics were localized already. Preserve
        # its rendered words for 45 rows and reflow 14 into two lines.
        at=get(FIELD+rel+4)-ROM
        require(any(a<=at<b for a,b in ((0x1706000,0x1706800),(0x1790000,0x1790c00))),
                f'Item {i} is not in the localized field effect pool.')
        lines=reflow_existing(src,at)
        if len(lines)>2:
            require(i in CONDENSED,f'New third line lacks an authored reflow ({i}).')
            lines=[packed(text) for text in CONDENSED[i]]
            checked_condensed.add(i)
        words=[]
        for n,line in enumerate(lines):
            words.extend(line)
            if n==0 and len(lines)==2:words.extend([0]*(LINE_CELLS-len(line)))
        words.append(0xffff)
        require(len(words)<=21,'Help has more than two physical lines.')
        data=pack('<'+'H'*len(words),*words)
        require(cursor+len(data)<=LABELS_END,'Help label section exhausted.')
        out[cursor:cursor+len(data)]=data
        pack_into('<I',table,rel+8,ROM+cursor)
        cursor+=len(data)
        count+=1
    require(checked_condensed==set(CONDENSED) and count==59, 'Unexpected effect coverage.')
    for i in range(ITEM_COUNT):
        at=i*ROW
        if i in PLACEHOLDERS:
            require(table[at:at+ROW]==native[at:at+ROW],'Placeholder changed.')
        else:
            require(table[at:at+8]==native[at:at+8] and table[at+12:at+ROW]==native[at+12:at+ROW],
                    'An item record field beyond the display Help pointer was modified.')
    out[TABLE:TABLE+table_size]=table
    pack_into('<I',out,REF,ROM+TABLE)
    print(f'{count} item Helps, {len(CONDENSED)} condensed; glyphs {START_GLYPH:#x}..{mark-1:#x}, scripts {LABELS:#x}..{cursor-1:#x}')
    return out


if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--font',type=Path,default=Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
    a=p.parse_args()
    patched=build(a.source.read_bytes(),a.font)
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
