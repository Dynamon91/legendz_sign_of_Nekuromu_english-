#!/usr/bin/env python3
"""Verify Ally's native rejection, journal transition and cold reward restore."""
from hashlib import sha256
from pathlib import Path
import struct

EWRAM = 0x21000
LINK = EWRAM + 0x3fbc0
ALLY = bytes.fromhex("a400e002e002ed02")


def get(path):
    return Path(path).read_bytes()


def state(path):
    s = get(path)
    return struct.unpack_from("<H", s, EWRAM+0x389d0)[0], s[LINK:LINK+128]


def main():
    ally = get("ally64.sav")
    assert len(ally) == 0x10000
    assert sha256(ally).hexdigest() == "11c2694b7259dd9dc66d6f7e04f9aeb1198c7d9f194236371f5674902619d97b"
    blank = get("ally-menu/2225.state")
    control = get("ally-owned-control.state")
    assert blank[:LINK] == control[:LINK] and blank[LINK+128:] == control[LINK+128:]
    assert blank[LINK:LINK+128] == b"\xff"*128
    start, departure_doll = state("owned/end.state")
    end, updated_doll = state("returned/end.state")
    cold, restored_doll = state("post-return/3155.state")
    assert start == 21 and end == cold == 76
    departed = get("owned/end.sav")
    finished = get("returned/end.sav")
    assert len(departed) == len(finished) == 131072
    assert "save-size 1 65536" in Path("owned.log").read_text()
    assert "save-size 2660 131072" in Path("owned.log").read_text()
    assert departed[0x1b000:0x1b004] == b"DQM\x02"
    assert departed[0x1b00c:0x1b08c] == departure_doll
    assert finished[0x1d000:0x1d004] == b"DQT1"
    assert finished[0x1d010:0x1d090] == updated_doll == restored_doll
    assert finished == get("post-return/end.sav") == get("diary-returned/end.sav")
    assert get("post-return/3155.state")[EWRAM+0x389d8:EWRAM+0x389e0] == ALLY
    print("mGBA: 64 → 128 KiB, 21 → 76 XP, restored exact Doll, no repeat award.")
    print("Diary localization and subsequent cold Continue are byte-identical on disk.")


if __name__ == "__main__":
    main()
