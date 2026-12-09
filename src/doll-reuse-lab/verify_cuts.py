"""Check at-flash-cut batteries and independent SkyEmu cold boots."""
from argparse import ArgumentParser
from pathlib import Path
from struct import unpack_from
from full_fixtures import fnv

SECTOR = 4096
D, E = 0x1D000, 0x1E000
DOLL, XP = 0x3FBC0, 0x389D0
RETURN_CUTS = ("before-reclaim", "after-reclaim", "partial-payload", "before-commit", "after-commit")
RESET_CUTS = ("before-reset", "partial-reset", "after-tombstones", "after-pending-reset")
RECOGNIZED = {"after-commit", "before-reset", "partial-reset"}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("work_dir", type=Path)
    parser.add_argument("full", type=Path)
    parser.add_argument("settled", type=Path)
    args = parser.parse_args()
    root = args.work_dir

    def battery(path):
        data = path.read_bytes()
        assert len(data) == 0x20000 and data[:4] == b"TAKA", path
        return data

    base, settled = battery(args.full), battery(args.settled)
    ret = battery(root/"ret/returned.sav")
    reset = battery(root/"rst/reset.sav")
    assert battery(root/"reset-retry/reset.sav") == reset, "Reset retry"
    assert ret == settled
    assert reset[:0x1B000] == settled[:0x1B000]
    row = settled[E:E+144]
    assert row[:4] == b"DQS1" and unpack_from("<I", row, 140)[0] == fnv(row[4:140])
    for name in RETURN_CUTS + RESET_CUTS:
        group = "ret" if name in RETURN_CUTS else "rst"
        src = battery(root/group/f"{name}.sav")
        cold = root/"boot"/name
        assert battery(cold/"cold.sav") == src, (name, "cold restart modified battery")
        first_ram = (cold/"cold-00.ram").read_bytes()
        assert len(first_ram) == 0x40000
        assert src[:0x10000] == settled[:0x10000], (name, "native campaign")
        assert unpack_from("<I", first_ram, XP)[0] == 2921, (name, "native XP")
        live = (cold/"cold-06.ram").read_bytes()
        assert len(live) == 0x40000
        assert live[DOLL:DOLL+128] == (row[12:140] if name in RECOGNIZED else b"\xff"*128), (name, "Doll")
        if group == "ret":
            assert src[0x10000:E] == base[0x10000:E] and src[E+SECTOR:] == base[E+SECTOR:], name
            expected = {
                "before-reclaim": base[E:E+SECTOR],
                "after-reclaim": b"\xff"*SECTOR,
                "partial-payload": b"\xff"+row[1:33]+b"\xff"*(SECTOR-33),
                "before-commit": b"\xff"+row[1:]+b"\xff"*(SECTOR-144),
                "after-commit": settled[E:E+SECTOR],
            }
            assert src[E:E+SECTOR] == expected[name], name
        else:
            assert src[:0x1B000] == settled[:0x1B000] and src[E+SECTOR:] == settled[E+SECTOR:], name
            expected = bytearray(settled)
            if name == "partial-reset":
                expected[D] = 0
            elif name in ("after-tombstones", "after-pending-reset"):
                expected[D:E+SECTOR] = reset[D:E+SECTOR]
                if name == "after-pending-reset":
                    expected[0x1B000:D] = reset[0x1B000:D]
            assert src == expected, (name, "reset changed unrelated bytes")
        print(f"{name}: campaign unchanged, no repeat reward, "
              + ("Doll restored" if name in RECOGNIZED else "Doll unavailable"))


if __name__ == "__main__":
    main()
