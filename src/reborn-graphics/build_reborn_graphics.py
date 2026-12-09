"""Fit the Reborn Guide's name into the native eight-sprite nameplate."""
import argparse,hashlib,struct,string
from pathlib import Path
BASE_HASH='a932f6e1e7f123ad6c1f40605ace2fde39133df59bcca66c2a4a7f2ea377b765'
NAME=0x1042c84
GLYPHS={c:0xa4+i for i,c in enumerate(string.ascii_uppercase)}
GLYPHS.update({c:0x2d5+i for i,c in enumerate(string.ascii_lowercase)})
def label(s):
    return struct.pack(f'<{len(s)+1}H',*(GLYPHS[c] for c in s),0xffff)
def patch(src):
    assert hashlib.sha256(src).hexdigest()==BASE_HASH
    old=label('Attendant')
    assert src[NAME:NAME+len(old)]==old
    # The 9th native 8x16 name sprite uses OBJ tiles D4/D5.
    # D5 is also the first portrait tile. A short semantic label
    # fixes both the orphan letter and the portrait overwrite,
    # without changing sprite rendering or the hatch flow.
    new=label('Guide').ljust(len(old),b'\xff')
    out=bytearray(src)
    out[NAME:NAME+len(new)]=new
    return out
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    opt=p.parse_args()
    patched=patch(opt.source.read_bytes())
    with opt.output.open('xb') as f:f.write(patched)
