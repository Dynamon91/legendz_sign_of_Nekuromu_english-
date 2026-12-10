"""Private battery fixtures for colliding vs separated native class-2 Dolls."""
from pathlib import Path
import struct
ROOT = Path('.')
START = 0x1d100
ALT = 0x1e000

def extract(s, offset=START):
    b = s[offset:offset+256]
    assert len(b)==256 and b[:4]==b'DQR1'
    return b

def read(n):
    return bytearray((ROOT/n/'end.sav').read_bytes())

def save(n,b):
    with (ROOT/n).open('xb') as f:
        f.write(b)

def put(s, b, where=START):
    out=bytearray(s)
    out[where:where+256]=b
    return out

h,m=[read(x) for x in ('harpy150','mermaid200')]
hr,mr=[extract(x) for x in (h,m)]
assert hr[4:36]==mr[4:36] and hr[20:22]==bytes.fromhex('0280') and hr[36:164]!=mr[36:164]
save('old-harpy-cross.sav',put(h,mr))
save('old-mermaid-cross.sav',put(m,hr))

h2,m2=[read(x) for x in ('newHarpy150','newMermaid200')]
h2r,m2r=[extract(x) for x in (h2,m2)]
assert h2r[4:20]==m2r[4:20] and h2r[22:36]==m2r[22:36]
assert h2r[20:22]==bytes.fromhex('5682') and m2r[20:22]==bytes.fromhex('1882')
for old,new in ((hr,h2r),(mr,m2r)):
    assert old[4:20]==new[4:20] and old[22:36]==new[22:36]
for n,b,r,old in (('harpy',h2,m2r,hr),('mermaid',m2,h2r,mr)):
    assert b[ALT:ALT+256]==b'\xff'*256
    mixed=put(b,r,ALT)
    assert b[ALT+256:ALT+512]==b'\xff'*256
    save(f'new-{n}-mixed.sav',put(mixed,old,ALT+256))
    save(f'new-{n}-wrong-only.sav',put(b,r))
    save(f'new-{n}-legacy-only.sav',put(b,old))
