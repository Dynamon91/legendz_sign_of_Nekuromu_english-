#!/usr/bin/env python3
"""Verify campaign preservation, fresh Reborn, and nickname persistence."""
import argparse
from hashlib import sha256
from pathlib import Path

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("upgraded", type=Path)
p.add_argument("after_reset", type=Path)
p.add_argument("original_run", type=Path)
p.add_argument("localized_run", type=Path)
p.add_argument("after_restart", type=Path)
a = p.parse_args()
before, reset = a.upgraded.read_bytes(), a.after_reset.read_bytes()
assert len(before) == len(reset) == 0x20000
assert before[:0x10000] == reset[:0x10000]
assert before[0x1e100:0x1e104] == b"DQT1" and reset[0x1e100:0x1e104] == b"\x00QT1"
for f in ("before-reborn-save.sav", "end.sav"):
    raw = (a.original_run / f).read_bytes()
    localized = (a.localized_run / f).read_bytes()
    assert len(raw) == len(localized) == 0x10000
    if f == "before-reborn-save.sav":
        assert raw == localized
    else:
        # The localized portrait uses fewer glyphs. Native rolls and
        # corresponding checksums can differ on independent new hatches.
        permitted = {0xc, 0x10, 0x100c, 0x1010}
        for start in (0x233e, 0x46f6, 0x833e, 0xa6f6):
            permitted.update(range(start, start + 0x14))
        assert {i for i,(l,r) in enumerate(zip(raw,localized)) if l!=r} <= permitted
    print(f"{f}: {len(localized)} bytes, SHA-256 {sha256(localized).hexdigest()}")
old = (a.localized_run / "before-reborn-save.sav").read_bytes()
new = (a.localized_run / "end.sav").read_bytes()
assert old == reset[:len(old)] and len(old) == len(new) == 0x10000
ally = bytes.fromhex("a400e002e002ed02")
assert ally not in old and new[0x232c:0x2334] == new[0x832c:0x8334] == ally
assert (a.after_restart / "end.sav").read_bytes() == new
print("Reset left the old campaign untouched; the new nickname persisted in both native mirrors.")
