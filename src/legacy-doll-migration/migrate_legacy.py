#!/usr/bin/env python3
"""Offline lab migration for two independently verified legacy battery images.

A DQS1 key doesn't identify the return attempt. Never infer provenance from
a matching eight-byte key (or player XP); require an exact verified capture.
"""
import argparse
import hashlib
from pathlib import Path
import struct

CAPTURES = {
    # Old settled-doll lab, observed native return followed by cold restore.
    "20dcafece395ba4a67452e0a53586d3a11ebbbb112641ef0282ca6ae9fc192db":
        ("SkyEmu", "f41aaf32781eaf322086b032"),
    "e8675dbee5c6049754bfe2bba12140ea77d1bd73e38c58cbdf6b8f8c463658f3":
        ("mGBA", "f41aaf32781eaf32dc77b032"),
}
COPY_OFFSETS = (0x4458, 0x4638, 0xa458, 0xa638)
JOURNAL = range(0x1d000, 0x1f000, 0x100)
BLANK = bytes([255]) * 256


def fnv32(data):
    h = 0x811c9dc5
    for v in data:
        h = ((h ^ v) * 0x01000193) & 0xffffffff
    return struct.pack("<I", h)


def plan(save):
    if len(save) != 0x20000 or any(save[o:o + 4] != b"TAKA" for o in (0, 0x1000)):
        raise ValueError("Not a recognized 128 KiB Legendz battery save.")
    identity = hashlib.sha256(save).hexdigest()
    if identity not in CAPTURES:
        raise ValueError("Return provenance is not verified for this exact save; no migration.")
    core, key_hex = CAPTURES[identity]
    key = bytes.fromhex(key_hex)
    if any(save[o:o + 12] != key for o in COPY_OFFSETS):
        raise ValueError("Native campaign copies do not agree with the verified return.")

    legacy, empty = [], []
    for o in JOURNAL:
        row = save[o:o + 256]
        if row == BLANK:
            empty.append(o)
        elif row[4:12] == key[:8]:
            if (row[:4] != b"DQS1" or row[140:144] != fnv32(row[4:140])
                    or row[144:] != BLANK[144:]):
                raise ValueError("Related record is damaged, reset, or already timestamp-bound.")
            legacy.append(row[12:140])
    if len(legacy) != 1 or not empty:
        raise ValueError("Need one intact legacy record and one wholly erased slot.")

    data = key + legacy[0]
    row = b"DQT1" + data + fnv32(data) + BLANK[148:]
    offset = empty[0]
    result = save[:offset] + row + save[offset + 256:]
    return core, offset, result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="128 KiB battery save, not a save state")
    parser.add_argument("--out", type=Path, help="new file only; omit to preview")
    args = parser.parse_args()
    try:
        core, offset, converted = plan(args.source.read_bytes())
        if args.out:
            # Exclusive create also refuses the original path, symlinks, and
            # existing backups. The source is never opened for writing.
            with args.out.open("xb") as target:
                target.write(converted)
    except (ValueError, OSError) as exc:
        parser.exit(1, f"{exc}\n")
    action = "Wrote an upgraded copy" if args.out else "Dry run; nothing written"
    print(f"{action}: {core} capture, one new Doll slot at 0x{offset:05x}")
    print(f"Output SHA-256: {hashlib.sha256(converted).hexdigest()}")


if __name__ == "__main__":
    main()
