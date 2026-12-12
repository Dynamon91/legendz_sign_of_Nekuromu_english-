#!/usr/bin/env python3
"""Lab-only English field/power notices; do not combine with other font edits yet."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, unpack_from

BASE='09077f61ed9801c05833841713b23798b3bb364b44a3ea6f74144c371b3e7a70'
TARGET='9d5151ba1ce04fa16a252c18eb31b9522c969e885cc1b2b15cf8a440637afde2'
ROM=0x08000000
D,G,W=0x1731000,0x1720000,0x2cff42
NEWW,TEXT=0x1e9b000,0x1e9c400
KINDS=('Fire','Wind','Water','Earth','Light','Dark')


def build(base):
    if sha256(base).hexdigest()!=BASE:
        raise ValueError('Replay this lab on the pinned forest-banner build only.')
    dst=bytearray(base)
    def p(n):
        return pack('<I',ROM+n)
    def install(at,old,new):
        if len(old)!=len(new) or dst[at:at+len(old)]!=old:
            raise ValueError(f'Unexpected data at {at:#x}.')
        dst[at:at+len(new)]=new
    def blank(at,b):
        install(at,b'\xff'*len(b),b)
    if [base[r:r+4] for r in (0xfc81d4,0xfc81d8,0xfc81e0)]!=[p(D),p(G),p(W)]:
        raise ValueError('Wrong renderer tables.')
    rows=[(0x3371c6,bytes.fromhex('6d009b00c1007a008f002f001e010701c600ffff'),'Field changed!')]
    rows.extend((0x3371da+30*i,pack('<H',0x11f+i)+bytes.fromhex('190055007b0073007f00650095007d00c100b000a400bb00c600ffff'),kind+' power max!') for i,kind in enumerate(KINDS))
    widths=bytearray(base[W:W+0x1000])
    codes={}
    alphabet=sorted(set(''.join(r[2] for r in rows)))
    slots=[*range(0x374,0x380),*range(0x396,0x3a0),*range(0x3a8,0x3b0)]
    if len(alphabet)>len(slots):
        raise ValueError('Not enough reserved glyph aliases.')
    for code,c in zip(slots,alphabet):
        codes[c]=code
        donor=0 if c==' ' else 0x2f0 if c=='!' else 0xa4+ord(c)-65 if c.isupper() else 0x2d5+ord(c)-97
        desc=base[D+donor*20:D+(donor+1)*20]
        right=0
        for quadrant,index in enumerate(unpack_from('<4H',desc,12)):
            at=G+2+32*index
            for i,b in enumerate(base[at:at+32]):
                x=(i%4)*2+8*(quadrant%2)
                if b&15: right=max(right,x+1)
                if b>>4: right=max(right,x+2)
        if not ((c==' ' and right==0) or (2<=right<=16)):
            raise ValueError(f'Wrong glyph dimensions for {c!r}.')
        widths[code]=5 if c==' ' else right+1
        blank(D+code*20,desc)
    blank(NEWW,widths)
    install(0xfc81e0,p(W),p(NEWW))
    cur=TEXT
    for i,(old,raw,label) in enumerate(rows):
        if base[old:old+len(raw)]!=raw or sum(widths[codes[c]] for c in label)>198:
            raise ValueError(f'Wrong native record or overflow for {label!r}.')
        blob=pack(f'<{len(label)+1}H',*(codes[c] for c in label),0xffff)
        blank(cur,blob)
        install(0xfc9664+i*4,p(old),p(cur))
        cur+=len(blob)
    if cur!=0x1e9c4e4 or sha256(dst).hexdigest()!=TARGET:
        raise ValueError('Unexpected batch output.')
    return dst


if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
