"""Verify the SkyEmu battery-only storage reuse test (no emulator state)."""
from argparse import ArgumentParser
from pathlib import Path
from struct import unpack_from
from full_fixtures import fnv

D, E, END = 0x1D000, 0x1E000, 0x1F000
KEY, DOLL, XP = 0x3874C, 0x3FBC0, 0x389D0


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("work_dir", type=Path)
    parser.add_argument("--reset", action="store_true")
    args = parser.parse_args()
    root = args.work_dir

    def battery(name):
        data = (root/name).read_bytes()
        assert len(data) == 0x20000 and data[:4] == b"TAKA", name
        return data

    def ram(name):
        data = (root/name).read_bytes()
        assert len(data) == 0x40000, name
        return data

    before = ram("before/before.ram")
    cold = ram("restart/cold-11.ram")
    baseline = battery("open/returned.sav")
    before_xp = unpack_from("<I", before, XP)[0]
    for name, initial, target in (
        ("open", "open.sav", D),
        ("first", "first.sav", E),
        ("both", "fixtures/both-pinned.sav", None),
    ):
        src = battery(initial)
        dst = battery(f"{name}/returned.sav")
        live = ram(f"{name}/returned.ram")
        assert dst[:0x10000] == baseline[:0x10000], (name, "native campaign")
        assert dst[0x10000:D] == src[0x10000:D], (name, "other upper sectors")
        assert dst[END:] == src[END:], (name, "final sector")
        assert unpack_from("<I", live, XP)[0] == before_xp + 176, name
        for sector in (D, E):
            row = dst[sector:sector+4096]
            if sector != target:
                assert row == src[sector:sector+4096], (name, "protected sector")
            else:
                assert row[:4] == b"DQS1" and row[144:] == b"\xff"*3952, name
                assert row[4:12] == live[KEY:KEY+8] and row[4:12] != src[0x1C804:0x1C80C], name
                assert row[12:140] == live[DOLL:DOLL+128], name
                assert unpack_from("<I", row, 140)[0] == fnv(row[4:140]), name
                assert row[:144] == baseline[D:D+144], name
        print(name, "protected both sectors" if target is None else f"wrote {target:#x}")
    returned = battery("first/returned.sav")
    assert battery("restart/cold.sav") == returned
    assert cold[DOLL:DOLL+128] == returned[E+12:E+140]
    assert unpack_from("<I", cold, XP)[0] == before_xp + 176
    print(f"Cold restart restored the exact Doll; battery unchanged, XP {before_xp} -> {before_xp+176}.")
    if args.reset:
        reset = battery("reset/reset.sav")
        assert reset[:0x1B000] == returned[:0x1B000] and reset[END:] == returned[END:]
        assert reset[0x1B000:D] == b"\xff"*8192
        expected = bytearray(returned[D:END])
        for offset in (*range(0, 0x1000, 256), 0x1000):
            assert expected[offset] == 0x44
            expected[offset] = 0
        assert reset[D:END] == expected
        assert battery("cancel/reset.sav") == returned
        assert battery("cleared/cold.sav") == reset
        after_reset = ram("cleared/cold-06.ram")
        assert after_reset[DOLL:DOLL+128] == b"\xff"*128
        assert unpack_from("<I", ram("cleared/cold-00.ram"), XP)[0] == before_xp + 176
        print("Reset changed only Doll records; cancel and post-Reset cold boot did not write the battery.")


if __name__ == "__main__":
    main()
