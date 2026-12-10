"""Private test ROMs only: substitute stock accessory header IDs, no gate edits."""
from argparse import ArgumentParser
from pathlib import Path

p=ArgumentParser(description=__doc__)
p.add_argument('pinned',type=Path)
p.add_argument('guarded',type=Path)
a=p.parse_args()
o=0x1601602
for inp,fn in ((a.pinned,'old'),(a.guarded,'guard')):
    b=inp.read_bytes()
    assert b[o]==0x25 and len(b)==0x2000000
    for hdr in (0x0a,0x01,0x03):
        with Path(f'{fn}-{hdr:02x}-QA.gba').open('xb') as f:
            f.write(b[:o]+bytes([hdr])+b[o+1:])
