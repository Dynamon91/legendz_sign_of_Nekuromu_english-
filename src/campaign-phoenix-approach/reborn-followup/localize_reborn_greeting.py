#!/usr/bin/env python3
"""Localize the native Reborn menu and five observed Ally dialogue records."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from struct import pack
from string import ascii_uppercase, ascii_lowercase

BASE = "34b331af19ba4601eee32d8486909ee666b307e0ecc73d1135aa590e39bc4a57"
KANA = " あいうえおかきくけこさしすせそたちつてとなにぬねのはひふへほまみむめもやゆよらりるれろわをんがぎぐげござじずぜぞだぢづでどばびぶべぼぱぴぷぺぽぁぃぅぇぉっゃゅょ"
GLYPH = {c: 0xa4+i for i,c in enumerate(ascii_uppercase)}
GLYPH.update({c: 0x2d5+i for i,c in enumerate(ascii_lowercase+" !?.,'-&()+:/@")})
GLYPH.update({" ": 0, "!": 0xc4, "?": 0xc5})
MENU = (
    (0x6494c0, "わざのしゅうとく", "Learn"),
    (0x6494e8, "きろくをみる  ", "Records"),
    (0x64954c, "しゅぎょう   ", "Train"),
    (0x64959c, "そのた     ", "More"),
)

def cells(s, length):
    if len(s) > length:
        raise ValueError(f"{s!r} too wide for {length} native cells")
    return [GLYPH[c] for c in s.ljust(length)]

def words(row):
    return pack(f"<{len(row)}H", *row)

def build(src):
    if sha256(src).hexdigest() != BASE:
        raise ValueError("Expected the pinned campaign development build.")
    out = bytearray(src)

    def put(off, old, new):
        old, new = words(old), words(new)
        if src[off:off+len(old)] != old or len(new) != len(old):
            raise ValueError(f"Unexpected record at {off:#x}")
        out[off:off+len(old)] = new

    for p, japanese, english in MENU:
        put(p, [0xd4,*map(KANA.index,japanese),0xffff],
            [0xd4,*cells(english,8),0xffff])

    msg = "こんどは なにを するの"
    put(0x63e5ba,[*map(KANA.index,msg),0xc5,0xfffe],
        [*cells("What's next?",len(msg)+1),0xfffe])

    # The dynamic move name is still emitted by FFC5 on the second line.
    put(0x6385d2,[*map(KANA.index,"やった"),0xc1,0xc1,0xc1,0xc6,0xfffd,
                  0xffc5,*map(KANA.index,"を おぼえたよ"),0xc6,0xfffe],
        [*cells("Learned",7),0xfffd,0xffc5,*cells("!",8),0xfffe])
    # Later Reborn's greeting and friend-trading hint. Keep all five
    # native line/advance boundaries and the original fixed allocations.
    greeting = (
        (0x636760,"24004d001e00c100c40000009400590039002600c100c400fdff","Hey, it's me"),
        (0x63677a,"1f001000000026002e003c0008002a0013000000010028002f0014000300c600feff","Glad I'm back!"),
        (0x639a12,"1400230039001100140000008f00c1007a000a00030006002e000c0013002900c500feff","Trade Dolls?"),
        (0x639a36,"600054007a008f00c1007a001a0000000a00030006002e000d0029001400fdff","Trading Dolls"),
        (0x639a56,"02004d000f0003000000100019000c0002002e0039002600d900feff","is more fun!"),
    )
    for pos, original, english in greeting:
        original=bytes.fromhex(original)
        if src[pos:pos+len(original)]!=original:
            raise ValueError(f"Unexpected greeting row at {pos:#x}")
        end=int.from_bytes(original[-2:],"little")
        new=words([*cells(english,len(original)//2-1),end])
        out[pos:pos+len(original)]=new

    return out

if __name__ == "__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    result=build(a.source.read_bytes())
    with a.output.open("xb") as f:
        f.write(result)
    print(sha256(result).hexdigest())
