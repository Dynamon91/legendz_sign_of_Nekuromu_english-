"""Finish the inventory sort hint and remove redundant Japanese Records suffixes."""
from pathlib import Path
import argparse,hashlib
BASE_HASH='4df700689d7135bf70747dd09828e5d8f93fed845ae6b18afd3553a705afb19e'
# The first tile of the inventory label already points to the English
# Skill List artwork. Its last two tiles came from the Japanese inventory
# asset, creating a mixed-language word. Use that same English row.
ENGLISH=0x61c134
INVENTORY=0x61c994
SIZE=0x40
def patch(src):
    assert hashlib.sha256(src).hexdigest()==BASE_HASH
    english=src[ENGLISH:ENGLISH+SIZE]
    current=src[INVENTORY:INVENTORY+SIZE]
    assert current!=english and any(english)
    assert set(v for x in current+english for v in (x>>4,x&15))<={0,2,14}
    out=bytearray(src)
    out[INVENTORY:INVENTORY+SIZE]=english
    # Records counts are already identified by English row labels.
    # The native formatter writes these Japanese counters after the
    # numbers. Blank only those cells and leave widths and values intact.
    for off,expected in (
        (0xc5f72,'0e208882'),(0xc5f76,'2e20c882'), # Link battles
        (0xc6038,'5b20a080'),                    # Soul Dolls
        (0xc608e,'0c20a080'),(0xc6092,'4f20e080'), # Guest types
        (0xc628c,'0c20a080'),(0xc6290,'4f20e080'), # Skills
        (0xc642e,'5b20b880'),                    # Cleared
        (0xc647a,'0620b880'),(0xc647e,'0220f880'), # Quests
    ):
        assert src[off:off+4]==bytes.fromhex(expected),hex(off)
        out[off]=0
    return out
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('output',type=Path)
    opt=p.parse_args()
    patched=patch(opt.source.read_bytes())
    with opt.output.open('xb') as f:f.write(patched)
