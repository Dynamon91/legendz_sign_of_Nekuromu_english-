"""Verify the recovery screenshots, exact flash preservation and restored XP."""
from argparse import ArgumentParser
from pathlib import Path
from struct import unpack_from
from hashlib import sha256
from PIL import Image

p=ArgumentParser(description=__doc__)
p.add_argument("work",type=Path)
p.add_argument("sky_seed",type=Path)
p.add_argument("mgba_seed",type=Path)
a=p.parse_args()
root=a.work

def pixels(path):
    im=Image.open(path).convert("RGB")
    assert im.size==(240,160)
    return im.tobytes()

def verify(name,seed,suffix,notice,names):
    d=root/name
    reference=seed.read_bytes()
    assert len(reference)==0x20000
    for save in names:
        assert (d/(save+".sav")).read_bytes()==reference,(name,save,"battery")
    main=pixels(d/(notice+suffix))
    confirm=pixels(d/("held-confirm"+suffix))
    assert main!=confirm
    assert pixels(d/("back"+suffix))==main
    assert pixels(d/("confirm-again"+suffix))==confirm
    assert pixels(d/("ignored-chord"+suffix))==confirm
    assert pixels(d/("title"+suffix)) not in (main,confirm)
    assert pixels(d/("loaded"+suffix)) not in (main,confirm)
    print(name+": warning, confirm, Back, held A, chord, restart and flash verified")

verify("sky-test",a.sky_seed,".ppm","return-55",("notice","confirm","back","loaded"))
verify("mgba-test",a.mgba_seed,".png","notice",("notice","back","loaded"))
sky=root/"sky-test"
assert unpack_from("<I",(sky/"notice.ram").read_bytes(),0x389d0)[0]==2921
old=(sky/"loaded.ram").read_bytes()
mgba=(root/"mgba-test/loaded.state").read_bytes()[0x21000:0x61000]
for r in (old,mgba):
    assert unpack_from("<I",r,0x389d0)[0]==2745
    assert r[0x3874c:0x38758]==bytes.fromhex("f41aaf32781eaf32aa19af32")
assert sha256((root/"sky-normal/returned.sav").read_bytes()).hexdigest()==    "a223f8739bd24666f1f399e94703f19f3ab49461d7c86b20e042bb59d90abc7d"
print("Both loaded the old pending quest at 2,745 XP; normal SkyEmu save unchanged.")
