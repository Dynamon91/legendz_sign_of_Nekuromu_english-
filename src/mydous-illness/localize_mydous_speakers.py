#!/usr/bin/env python3
"""Supply English speaker labels for the Priest, Boy and General."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack_into, unpack_from

BASE = '467358b43f2b25db8e8f700682b5d658bbdb84a54a9ffddc9298c4b213955019'
ROM = 0x08000000
RECORDS = (
    (0xfc6e5c, 0x081ded34, (5,20,10,25,10,0xffff), 0x1000b80, 'Boy'),
    (0xfc6e64, 0x081ded4c, (12,46,6,46,0xffff), 0x1000ba0, 'Priest'),
    (0xfc6e70, 0x081ded68, (12,80,3,49,46,0xffff), 0x1000bc0, 'General'),
)
def build(src):
    if sha256(src).hexdigest()!=BASE:
        raise ValueError('Expected the verified Mydous Entry Pass build.')
    out=bytearray(src)
    for slot,native,stock,free,english in RECORDS:
        assert unpack_from('<I',src,slot)==(native,)
        assert unpack_from(f'<{len(stock)}H',src,native-ROM)==stock
        title=[0xa4+ord(c)-65 if c.isupper() else 0x2d5+ord(c)-97 for c in english]+[0xffff]
        assert src[free:free+2*len(title)]==b'\xff'*(2*len(title))
        pack_into(f'<{len(title)}H',out,free,*title)
        pack_into('<I',out,slot,ROM+free)
    return bytes(out)

if __name__ == '__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
