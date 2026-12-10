#!/usr/bin/env python3
"""Add a checked disposable-wallet callback to the pinned mGBA harness."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path

p = ArgumentParser(description=__doc__)
p.add_argument('base', type=Path)
p.add_argument('output', type=Path)
a = p.parse_args()
s = a.base.read_bytes()
assert sha256(s).hexdigest() == 'c20525d6e386aa8f954d567d8b6d40425f3c7c671e33c36e13fd062de2fa39b0'
marker = "  if c=='battery':\n"
callback = """  if c=='wallet':
   # Disposable fixture only, checked against serialized EWRAM.
   st=C.create_string_buffer(core.retro_serialize_size())
   assert core.retro_serialize(st,len(st))
   addr=core.retro_get_memory_data(2)+0x363d4
   assert C.string_at(addr,4)==st.raw[0x573d4:0x573d8]==bytes.fromhex('64000000')
   C.c_uint32.from_address(addr).value=int(a[0])
"""
decoded = s.decode()
assert decoded.count(marker) == 1
with a.output.open('x') as out:
    out.write(decoded.replace(marker, callback+marker))
