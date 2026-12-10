"""Check the cold Middlesouth campaign and the matched attack/reward traces."""
from argparse import ArgumentParser
from pathlib import Path
from struct import unpack_from
import hashlib

def rd(path):return Path(path).read_bytes()
def ram(path):return rd(path)[0x21000:0x61000]
def u16(b,o):return unpack_from("<H",b,o)[0]

def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument("replay",type=Path)
    p.add_argument("reborn",type=Path)
    args=p.parse_args()
    base=args.replay
    orig=args.reborn
    first=rd(orig/"end.sav")
    assert len(first)==0x20000 and first[:4]==b"TAKA"
    assert first[0x1d000:0x1d004]==b"DQR1"
    assert u16(first,0x1d014)==0x8000
    early=ram(orig/"27850.state")
    assert early[0x38a20]==0 and u16(early,0x389c8)==1
    save=rd(base/"campaign-copy.sav")
    readback=rd(base/"cold-readback.sav")
    assert readback==save[:len(readback)]
    assert save[:0x10000]!=first[:0x10000]
    assert save[0x10000:]==first[0x10000:]
    a,b=(ram(base/f"{n}.state") for n in ("saved-field","cold-field"))
    assert u16(a,0x363d4)==u16(b,0x363d4)==100
    assert a[0x389c8:0x38a34]==b[0x389c8:0x38a34]
    assert a[0x36300:0x36340]==b[0x36300:0x36340]
    old=ram("attack-fixture-old/end.state")
    en=ram("attack-fixture-en/end.state")
    assert old[0x36300:0x39bd8]==en[0x36300:0x39bd8]
    a,b=(rd(f"gold-{p}/end.sav") for p in ("original","integrated"))
    assert len(a)==0x20000 and a==b
    assert hashlib.sha256(a).hexdigest()=="5d14f51955245fd6d7c0c4c67e3c863ac5a0d5160f74f55d05b8b26f10b4155a"
    print("Fresh Reborn -> native field -> Save -> cold Continue, matched battle and Gold Pit save.")

if __name__=="__main__":
    main()
