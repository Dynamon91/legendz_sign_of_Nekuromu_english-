"""Clarify the native discard confirmations without changing their actions."""
import argparse,hashlib,struct,string
from pathlib import Path
BASE_HASH='4e347c340d59e38c17ca4f02859d8dfd97442848bc57cf10caed7e88d37c12ec'
GLYPHS={c:0xa4+i for i,c in enumerate(string.ascii_uppercase)}
GLYPHS.update({c:0x2d5+i for i,c in enumerate(string.ascii_lowercase+" !?.,'-&()+:/@")})
GLYPHS[' ']=0
RECORDS = (
    (0x6312da,(38,43,12,2,60,13,6,197),'Discard?'),
    (0x6312ec,(36,34,41,0,0,13,19,41),'No   Yes'),
    (0x6312fe,(30,46,20,22,2,2,25,197),'Really?'),
    (0x631310,(30,46,20,3,22,197,0,0),'Confirm?'),
    (0x631322,(143,193,122,45,13,19,41,0),'Discard'),
    (0x631334,(211,211,211,13,19,31,12,16),'Deleted.'),
)
def words(*v):
    return struct.pack(f'<{len(v)}H',*v)

def encode(s):
    return tuple(GLYPHS[c] for c in s)

def patch(src):
    assert hashlib.sha256(src).hexdigest()==BASE_HASH
    r=bytearray(src)
    for pos,before,en in RECORDS:
        assert src[pos:pos+18]==words(*before,0xffff)
        assert len(en)<=8
        # Both choice boxes occupy fixed native cells: 0–2 and 5–7.
        # They retain their order, size, padding, and positions.
        codes=encode(en.ljust(8))
        r[pos:pos+18]=words(*codes,0xffff)
    p=0x1797000
    before=words(*encode('Wait for the game'),0xfffd,*encode('sync the Doll.'),0xfffe,0xffff)
    # Keep the existing typewriter page boundary and record length.
    # A concise complete sentence fits both original line widths.
    after=words(*encode('Wait for the Doll'),0xfffd,*encode('to sync.'.ljust(14)),0xfffe,0xffff)
    assert src[p:p+len(before)]==before and len(after)==len(before)
    r[p:p+len(after)]=after
    return r
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    arg=p.parse_args()
    patched=patch(arg.source.read_bytes())
    with arg.output.open('xb') as f:f.write(patched)
