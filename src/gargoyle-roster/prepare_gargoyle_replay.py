"""Generate disposable Gargoyle fixture controls from pinned mGBA inputs."""
from hashlib import sha256
from pathlib import Path
import argparse

CORE='1ef09bf0aa2f21be62c487b8a9c102e5629d4dbc1f971fdc956819f71c45e479'
TELEMETRY='c20525d6e386aa8f954d567d8b6d40425f3c7c671e33c36e13fd062de2fa39b0'
HATCH='a3728316db1c98bd588e33a089d5b5cb3ebd291577b38a17addfc44b134c3d90'
CODE="""  if c in ('wallet','clear-reborn-bit'):
   # Exact pinned mGBA core only. Validate live memory against its snapshot.
   st=C.create_string_buffer(core.retro_serialize_size())
   assert core.retro_serialize(st,len(st))
   ptr=core.retro_get_memory_data(2)
   assert C.string_at(ptr+0x36302,1)==st.raw[0x57302:0x57303]==bytes.fromhex('20')
   assert C.string_at(ptr+0x363d4,4)==st.raw[0x573d4:0x573d8]
   wallet=C.c_uint32.from_address(ptr+0x363d4)
   if c=='wallet':
    assert wallet.value==100 and int(a[0]) in (299,300)
    wallet.value=int(a[0])
   else:
    assert wallet.value==300
    C.c_uint8.from_address(ptr+0x36302).value &= ~0x20
"""

def verify(path,h):
    b=path.read_bytes()
    if sha256(b).hexdigest()!=h:
        raise ValueError(f'Unexpected QA dependency: {path.name}')
    return b

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('prior_telemetry',type=Path)
    p.add_argument('prior_hatch_script',type=Path)
    a=p.parse_args()
    verify(Path('mgba_libretro.so'),CORE)
    t=verify(a.prior_telemetry,TELEMETRY).decode()
    h=verify(a.prior_hatch_script,HATCH).decode()
    marker="  if c=='battery':"
    assert t.count(marker)==1 and h.count('buttons=$3\n')==1
    with Path('telemetry.py').open('x') as out:
        out.write(t.replace(marker,CODE+marker))
    with Path('hatch_wallet.sh').open('x') as out:
        out.write(h.replace('buttons=$3\n','buttons=$3\nev+=("1260:wallet:$4")\n'))
