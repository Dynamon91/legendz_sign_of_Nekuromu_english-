#!/usr/bin/env python3
"""Verify the offline conversion and both cores' cold boot/Reset captures."""
from pathlib import Path
import subprocess
import sys
import tempfile

from migrate_legacy import plan

CASES = (
    ("sky", "sky-second-record.sav", 2921),
    ("mgba", "second-record.sav", 2918),
)
NEGATIVE = (
    "sky-writeahead-retry-later.sav", "sky-writeahead-pre-native.sav",
    "sky-cut-before-commit.sav", "sky-cut-partial-reset.sav",
    "sky-reset-confirmed.sav", "sky-bound-delayed.sav", "full-first-pinned.sav",
)


def differences(a, b):
    assert len(a) == len(b)
    return {i for i, (x, y) in enumerate(zip(a, b)) if x != y}


def main():
    for source, file, xp in CASES:
        original = Path(file).read_bytes()
        new_file = Path(f"{source}-upgraded.sav")
        upgraded = new_file.read_bytes()
        _, slot, expected = plan(original)
        assert slot == 0x1e100 and upgraded == expected
        assert differences(original, upgraded) <= set(range(slot, slot + 148))
        payload = original[0x1e00c:0x1e08c]
        assert upgraded[slot+16:slot+144] == payload
        for core, ext, offset in (("sky", "ram", 0), ("mgba", "state", 0x21000)):
            for mode, battery in (("original", original), ("upgraded", upgraded)):
                folder = Path(f"{core}-{source}-{mode}")
                assert (folder / "cold.sav").read_bytes() == battery
                field = (folder / f"cold-00.{ext}").read_bytes()[offset:]
                after = (folder / f"cold-11.{ext}").read_bytes()[offset:]
                assert int.from_bytes(field[0x389d0:0x389d2], "little") == xp
                virtual = after[0x3fbc0:0x3fc40]
                if mode == "original":
                    assert virtual == b"\xff" * 128
                else:
                    assert virtual == payload
                    assert int.from_bytes(after[0x389d0:0x389d2], "little") == xp
            print(f"{core} cold-booted {source} export: restored 128 Doll bytes, kept {xp} XP.")

        def reset_capture(which):
            return (Path(f"{source}-{which}-migrated") / "reset.sav").read_bytes()

        assert reset_capture("cancel") == upgraded
        reset = reset_capture("reset")
        # Exact expected reset: pending storage erased and every valid settled
        # row tombstoned, including the newly migrated copy. Nothing else.
        expect = bytearray(upgraded)
        expect[0x1b000:0x1d000] = b"\xff" * 0x2000
        count = 0
        for o in range(0x1d000, 0x1f000, 0x100):
            if expect[o:o+4] in (b"DQS1", b"DQT1"):
                expect[o] = 0
                count += 1
        assert reset == expect and reset[slot] == 0
        print(f"{source} Reset: cancel unchanged, confirm cleared pending data and retired {count} Doll records.")


    a, b = [Path(p).read_bytes() for p in (CASES[0][1], NEGATIVE[0])]
    assert a[0x1e000:0x1e100] == b[0x1e000:0x1e100]
    assert a[0x4458:0x4460] == b[0x4458:0x4460]
    assert a[0x4460:0x4464] != b[0x4460:0x4464]

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        altered = bytearray(a)
        altered[0x1e020] ^= 1
        (tmp / "damaged.sav").write_bytes(altered)
        (tmp / "truncated.sav").write_bytes(a[:0x10000])
        script = Path(__file__).with_name("migrate_legacy.py")
        for file in (*NEGATIVE, tmp / "damaged.sav", tmp / "truncated.sav", "sky-upgraded.sav"):
            out = tmp / "must-not-exist.sav"
            src = Path(file).read_bytes()
            p = subprocess.run([sys.executable, script, file, "--out", out], capture_output=True)
            assert p.returncode == 1 and not out.exists() and Path(file).read_bytes() == src
        out = tmp / "existing.sav"
        out.write_bytes(b"untouchable")
        p = subprocess.run([sys.executable, script, CASES[0][1], "--out", out], capture_output=True)
        assert p.returncode == 1 and out.read_bytes() == b"untouchable"
        p = subprocess.run([sys.executable, script, CASES[0][1]], capture_output=True)
        assert p.returncode == 0 and b"Dry run" in p.stdout
    print("Rejected 10 unsafe or unsupported inputs and one existing destination.")


if __name__ == "__main__":
    main()
