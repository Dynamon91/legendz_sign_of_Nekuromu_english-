"""Write a new Legendz Flash Lab save with unused Auto-Quest journal slots freed.

Use only with a raw 128 KiB battery save exported while the emulator is closed.
Leave the original save untouched. The file may use the .sav or .srm extension.
"""
from argparse import ArgumentParser
from pathlib import Path
from struct import unpack_from

START, END, SLOT = 0x1b000, 0x1d000, 0x100
EMPTY = b'\xff' * SLOT
TAG = b'DQM\x02'

def renew(save):
    if len(save) != 0x20000:
        raise ValueError("Expected a raw 128 KiB Flash Lab battery save, not a save state")
    retained = []
    spare = []
    outside = (save[:START], save[END:])
    for off in range(START, END, SLOT):
        record = save[off:off+SLOT]
        if record == EMPTY:
            continue
        if record[:4] != TAG or record[-32:] != b'\xff'*32:
            raise ValueError(f"Unknown journal record at {off:#x}; no changes written")
        start, end = unpack_from('<2I', record, 4)
        if not (0 < start < end and end-start <= 86400):
            raise ValueError(f"Unexpected record times at {off:#x}; no changes written")
        if any(record[4:12] in block for block in outside):
            retained.append(off)
        else:
            spare.append(off)
    if spare and not retained:
        raise ValueError("No matching quest records in this save; no changes written")
    out = bytearray(save)
    for off in spare:
        out[off:off+SLOT] = EMPTY
    return bytes(out), len(spare), len(retained)

def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('source',type=Path)
    parser.add_argument('output',type=Path)
    a=parser.parse_args()
    try:
        cleaned, cleared, retained = renew(a.source.read_bytes())
        with a.output.open('xb') as f:
            f.write(cleaned)
    except (OSError,ValueError) as e:
        parser.exit(2, f"{e}\n")
    print(f"Freed {cleared} journal slots; preserved {retained} referenced records. Original untouched.")

if __name__ == '__main__':
    main()
