"""Use an isolated English name lookup for the Reborn portrait."""
from pathlib import Path
import argparse, csv, hashlib, struct, string
BASE_HASH='4e2c54684ff130e2fe8f4d99e0323768ccb98bd0ea66db57b392cdf438bbea7e'
ROM=0x8000000
OLD,END,CLONE,START,LIMIT=0x3c9b20,0x3cb500,0x173c000,0x173da00,0x1740000
READER=0xbfde4
GLYPHS={c:0xa4+i for i,c in enumerate(string.ascii_uppercase)}
GLYPHS.update({c:0x2d5+i for i,c in enumerate(string.ascii_lowercase+" !?.,'-&()+:/@")})
GLYPHS.update({c:0xc9+i for i,c in enumerate(string.digits)})
GLYPHS[' ']=0

def patch(src,rows):
    if hashlib.sha256(src).hexdigest()!=BASE_HASH:
        raise ValueError('Expected Reborn Naming Hotfix')
    assert struct.unpack_from('<I',src,READER)[0]==ROM+OLD
    r=bytearray(src)
    end=CLONE+END-OLD
    assert end<=START and r[CLONE:end]==b'\xff'*(end-CLONE)
    r[CLONE:end]=src[OLD:END]
    allowed=set(range(CLONE,end))
    cursor=START
    cache={}
    seen=set()
    for pos,full,short in rows:
        rec=int(pos,16)
        assert OLD<=rec<END-0x1c and (rec-OLD)%0x1c==0 and rec not in seen
        assert full and 0<len(short)<=8
        seen.add(rec)
        ptr=CLONE+rec-OLD+4
        orig=struct.unpack_from('<I',src,rec+4)[0]
        assert ROM<=orig<ROM+len(src) and r[ptr:ptr+4]==src[rec+4:rec+8]
        if short not in cache:
            blob=struct.pack(f'<{len(short)+1}H',*(GLYPHS[c] for c in short),0xffff)
            end=cursor+len(blob)
            assert end<=LIMIT and r[cursor:end]==b'\xff'*len(blob)
            r[cursor:end]=blob; cache[short]=cursor
            allowed.update(range(cursor,end))
            cursor=end
        struct.pack_into('<I',r,ptr,ROM+cache[short])
    struct.pack_into('<I',r,READER,ROM+CLONE)
    allowed.update(range(READER,READER+4))
    assert src[OLD:END]==r[OLD:END]
    assert all(i in allowed for i,(before,after) in enumerate(zip(src,r)) if before!=after)
    print(f'{len(rows)} Reborn name entries; {len(cache)} unique labels.')
    return r
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    opt=p.parse_args()
    with Path(__file__).with_name('reborn_names.tsv').open(encoding='utf-8',newline='') as f:
        out=patch(opt.source.read_bytes(),list(csv.reader(f,delimiter='\t')))
    with opt.output.open('xb') as f:f.write(out)
