"""Private, byte-exact swap controls for new native same-class matches."""
from pathlib import Path
ROW=0x1d100
for name,base,other in (('class4-cross','test-old-0a','live-gargoyle'),('class7-cross','test-old-01','test-old-03')):
    src=bytearray(Path(base,'end.sav').read_bytes())
    wrong=Path(other,'end.sav').read_bytes()[ROW:ROW+256]
    assert src[ROW:ROW+36]==wrong[:36] and wrong[:4]==b'DQR1'
    assert src[ROW+36:ROW+164]!=wrong[36:164]
    src[ROW:ROW+256]=wrong
    with Path(name+'.sav').open('xb') as f:f.write(src)
