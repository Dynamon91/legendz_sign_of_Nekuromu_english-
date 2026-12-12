#!/usr/bin/env python3
"""Use native-width Wisp and Ifrit nameplates, and localize Ifrit's rental dialogue."""
import struct
from hashlib import sha256
from pathlib import Path
from argparse import ArgumentParser
BASE='e9ee36f657876cc378f5629e884f3b19f8bddbe4a51554427d296b4ba382dd07'
TARGET='b7573147d80857ffbd90abff83a65bddd378d8c091c37332f3ceadcff9062d85'
ROM=0x08000000
REF,OLD,END,NEW=0xbf278,0x3c9b20,0x3cb500,0x1fa4000
NAMES=((0x3c9bc8,(0x083c8448,0x083c845c),'Wisp'),(0x3ca798,(0x083c900e,0x083c901a),'Ifrit'))
DIALOG=(
 (0xfcf818,0x60d5d8,0x1fbbf00,'0300050005000500c100c100c100fdff56007b002d0000007b007f0061007a000d00290007000600c100c100c100ffff',('Rrraah!', 'Rent me, huh?')),
 (0xfcf81c,0x60d608,0x1fbbf50,'0300050005000500c100c100c100fdff56007b0000002f002e003e0029003800c100c100c100ffff',('Rrraah!', "I'll go all out!")),
)
def build(base):
    assert sha256(base).hexdigest()==BASE
    dst=bytearray(base)
    def ptr(off):return struct.unpack_from('<I',base,off)[0]
    def wordlist(v):return struct.pack('<'+'H'*len(v),*v)
    def blank(off,blob):
        assert dst[off:off+len(blob)]==b'\xff'*len(blob),(hex(off),len(blob))
        dst[off:off+len(blob)]=blob
    punctuation={' ':0,'?':0xc5,'!':0xc4,'.':0x2f2,',':0x2f3,"'":0x2f4,'-':0x2f5}
    def code(c):
        if c in punctuation:return punctuation[c]
        if 'A'<=c<='Z':return 0xa4+ord(c)-65
        if 'a'<=c<='z':return 0x2d5+ord(c)-97
        raise ValueError(c)
    assert ptr(REF)==ROM+OLD
    table=bytearray(base[OLD:END]);cursor=NEW+len(table)
    for at,expected,label in NAMES:
        assert struct.unpack_from('<2I',base,at)==expected and len(label)<=8
        blob=wordlist(tuple(map(code,label))+(0xffff,))
        blank(cursor,blob)
        struct.pack_into('<2I',table,at-OLD,ROM+cursor,ROM+cursor)
        cursor+=len(blob)
    for i in range(0,len(table),28):
        assert table[i+8:i+28]==base[OLD+i+8:min(OLD+i+28,END)]
        if OLD+i not in {r[0] for r in NAMES}:assert table[i:i+8]==base[OLD+i:OLD+i+8]
    blank(NEW,table);struct.pack_into('<I',dst,REF,ROM+NEW)
    for ref,src,out,old,pages in DIALOG:
        expected=bytes.fromhex(old)
        assert ptr(ref)==ROM+src and base[src:src+len(expected)]==expected
        cells=tuple(map(code,pages[0]))+(0xfffd,)+tuple(map(code,pages[1]))+(0xffff,)
        assert [i for i in cells if i>=0xff00]==[i for i in struct.unpack('<'+'H'*(len(expected)//2),expected) if i>=0xff00]
        assert max(map(len,pages))<=16
        blank(out,wordlist(cells));struct.pack_into('<I',dst,ref,ROM+out)
    assert sha256(dst).hexdigest()==TARGET
    return bytes(dst)
if __name__=='__main__':
    p=ArgumentParser(description=__doc__);p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args()
    patched=build(a.source.read_bytes())
    with a.output.open('xb') as f:f.write(patched)
    print(sha256(patched).hexdigest())
