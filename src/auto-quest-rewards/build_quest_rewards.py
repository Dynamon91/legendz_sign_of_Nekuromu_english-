"""Localize the native Auto-Quest results card, without touching rewards."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack, pack_into, unpack_from

ROM=0x8000000
BASE_HASH={
    '92567d7354bea847555822bf50f5528b2f6fa1cb5be74a8511dce560dc87ce4c',
    'b8220618011c66393a0c8733e2833f85755e4bd4eee220f4c48ecb6be93213be',
}
LABELS=0x18a1000

def encode(s):
    def code(c):
        if c==' ': return 0
        if c=='!': return 0xc4
        if c==':': return 0xec
        if 'A'<=c<='Z': return 0xa4+ord(c)-ord('A')
        if 'a'<=c<='z': return 0x2d5+ord(c)-ord('a')
        raise ValueError(c)
    return pack('<'+'H'*(len(s)+1), *(code(c) for c in s), 0xffff)

def patch(src):
    assert sha256(src).hexdigest() in BASE_HASH
    out=bytearray(src)
    p=LABELS
    def ptr(ref,old,new):
        assert unpack_from('<I',out,ref)[0]==ROM+old
        pack_into('<I',out,ref,ROM+new)
    def label(ref, old, s, limit):
        nonlocal p
        assert len(s)<=limit
        raw=encode(s)
        assert out[p:p+len(raw)]==b'\xff'*len(raw)
        out[p:p+len(raw)]=raw
        ptr(ref,old,p);p+=len(raw)

    # Prefix/suffix tiles and result types are used only by the quest card.
    label(0xf7740,0x623812,'XP:',4)
    label(0xf7748,0x62382e,'',4)
    label(0xf78c8,0x62385c,'',4)
    label(0xfd4340,0x62383a,'Item:',6)
    label(0xfd434c,0x623844,'Item:',6)
    label(0xfd4350,0x62384e,'Key:',6)
    label(0xfd4354,0x623890,'No item found',21)
    label(0xfd4358,0x623866,'Clear!',6)
    label(0xfd435c,0x623874,'Found!',6)
    label(0xfd4360,0x623882,'Failed',6)

    # Reuse the same localized names the native inventories already display.
    # These three reads belong to the card; the award routine uses stock tables.
    ptr(0xf77d4,0x1ddd90,0x1706800)
    ptr(0xf77ec,0x1dea10,0x1796800)
    ptr(0xf7838,0x1deb0c,0x1794800)
    # One blank tile between the five-cell "Item:" prefix and the name.
    # These are display columns; the result IDs remain in their original bytes.
    for off in (0xf77e6,):
        assert out[off:off+2]==b"\x06\x27"
        out[off:off+2]=b"\x07\x27"
    assert p<LABELS+0x400
    return out

if __name__=='__main__':
    a=ArgumentParser(description=__doc__)
    a.add_argument('source',type=Path); a.add_argument('output',type=Path)
    p=a.parse_args()
    data=patch(p.source.read_bytes())
    with p.output.open('xb') as f:f.write(data)
