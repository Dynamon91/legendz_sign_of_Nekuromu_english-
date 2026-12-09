"""Use an English name lookup for the battle nameplate and entrance ticker."""
import argparse, csv, hashlib, struct, string
from pathlib import Path
BASE_HASH='c6b578158224fcc82afef42c3e2c77ec18ddead64665e9a62db4cde71562c6c8'
ROM=0x8000000
SOURCE,END,CLONE,STRINGS,LIMIT=0x3c9b20,0x3cb500,0x1738000,0x173a000,0x173c000
# Each reader was isolated by swapping one pointer at a time in mGBA.
# Other menus, scripted dialogue and creature stats keep their old lookups.
HUD,TICKER=0x104a98,0xbd32c
GLYPHS={c:0xa4+i for i,c in enumerate(string.ascii_uppercase)}
GLYPHS.update({c:0x2d5+i for i,c in enumerate(string.ascii_lowercase+" !?.,'-&()+:/@")})
GLYPHS.update({c:0xc9+i for i,c in enumerate(string.digits)})
GLYPHS[' ']=0
def patch(src,rows):
    if hashlib.sha256(src).hexdigest()!=BASE_HASH:
        raise ValueError('Expected Battle Messages English Preview')
    assert struct.unpack_from('<I',src,0xfc81d4)[0]==ROM+0x1731000 # extended battle font
    r=bytearray(src)
    end=CLONE+END-SOURCE
    assert end<=STRINGS and r[CLONE:end]==b'\xff'*(end-CLONE)
    r[CLONE:end]=src[SOURCE:END]
    allowed=set(range(CLONE,end))
    for p in (HUD,TICKER):
        assert struct.unpack_from('<I',src,p)[0]==ROM+SOURCE
        struct.pack_into('<I',r,p,ROM+CLONE)
        allowed.update(range(p,p+4))
    cache={};seen=set();cursor=STRINGS
    for pos,prior,full,label in rows:
        rec,expected=int(pos,16),int(prior,16)
        assert SOURCE<=rec<=END-0x1c and (rec-SOURCE)%0x1c==0 and rec not in seen
        assert full and 0<len(label)<=8 and label.strip()==label
        seen.add(rec)
        slot=CLONE+rec-SOURCE+4
        assert struct.unpack_from('<I',r,slot)[0]==expected and 0x083c8300<=expected<0x083c9b20
        if label not in cache:
            blob=struct.pack(f'<{len(label)+1}H',*(GLYPHS[c] for c in label),0xffff)
            end=cursor+len(blob)
            assert end<=LIMIT and r[cursor:end]==b'\xff'*len(blob)
            r[cursor:end]=blob; cache[label]=cursor
            cursor=end
        struct.pack_into('<I',r,slot,ROM+cache[label])
    allowed.update(range(STRINGS,cursor))
    assert src[SOURCE:END]==r[SOURCE:END]
    assert all(i in allowed for i,(before,after) in enumerate(zip(src,r)) if before!=after)
    print(f'{len(rows)} added battle name entries; {len(cache)} unique labels.')
    return r
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    opt=p.parse_args()
    with Path(__file__).with_name('battle_names.tsv').open(encoding='utf-8',newline='') as f:
        out=patch(opt.source.read_bytes(),list(csv.reader(f,delimiter='\t')))
    with opt.output.open('xb') as f:f.write(out)
