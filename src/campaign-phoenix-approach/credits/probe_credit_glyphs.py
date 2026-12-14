#!/usr/bin/env python3
"""BLVJ staff-roll tokenizer and bounded, disposable renderer probe.

Control widths are a hypothesis from the preceding game's documented
credits. Never use the marker build as the campaign or release ROM.
"""
import argparse
import collections
import hashlib
from pathlib import Path

START, END = 0x9D81F8, 0x9D8A61
STOCK_ROLL = "f9702e55f7192c38131f563c6d660e0b52c5aca525180f74aaaadf07104775fd"
SUPPORTED = {
    "aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556",
    "3790568d5ed8c6ae8e3c31db24451a2c663ec88e2a38d8dd5ed670159d990653",
}
CONTROLS = {0xF1: 2, 0xF2: 2, 0xF3: 1, 0xFD: 1, 0xFF: 1}

def tokens(stream):
    i = 0
    while i < len(stream):
        tag = stream[i]
        if tag <= 0xF0:
            end = i + 1
            while end < len(stream) and stream[end] <= 0xF0:
                end += 1
            yield i, "glyph", stream[i:end]
        else:
            width = CONTROLS.get(tag)
            if width is None or i + width > len(stream):
                raise ValueError(f"Unknown or incomplete control at {START+i:#x}: {tag:#x}")
            end = i + width
            if tag == 0xFF:
                if end != len(stream):
                    raise ValueError("Unexpected trailing bytes after the terminator")
                yield i, tag, stream[i:end]
                return
            yield i, tag, stream[i:end]
        i = end
    raise ValueError("No credits terminator")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rom", type=Path)
    parser.add_argument("--probe", type=Path)
    parser.add_argument("--offset", type=lambda s: int(s, 0))
    parser.add_argument("--expected", type=bytes.fromhex)
    parser.add_argument("--replacement", type=bytes.fromhex)
    args = parser.parse_args()
    rom = args.rom.read_bytes()
    if hashlib.sha256(rom).hexdigest() not in SUPPORTED:
        raise ValueError("Wrong ROM revision or not the exact pinned campaign build")
    original = rom[START:END]
    if hashlib.sha256(original).hexdigest() != STOCK_ROLL:
        raise ValueError("The original staff roll does not match the audit")
    rows = list(tokens(original))
    print("Candidate control counts:", dict(collections.Counter(
        f"{kind:02X}" for _, kind, _ in rows if isinstance(kind, int))))
    if args.probe is None:
        if any(x is not None for x in (args.offset, args.expected, args.replacement)):
            parser.error("Probe arguments require --probe")
        return
    offset = args.offset
    before, after = args.expected, args.replacement
    if offset is None or not before or not after or before == after or len(before) != len(after):
        parser.error("Specify an absolute offset and distinct, same-length expected/replacement hex")
    if len(before) > 16 or max(after) > 0xF0:
        parser.error("Probe is limited to 16 candidate glyph bytes; controls cannot be inserted")
    if not any(t == "glyph" and START+i <= offset and offset+len(before) <= START+i+len(b)
               for i, t, b in rows) or rom[offset:offset+len(before)] != before:
        raise ValueError("Target bytes are not the expected portion of a single glyph run")
    candidate = rom[:offset] + after + rom[offset+len(before):]
    if [(i,t,b) for i,t,b in tokens(candidate[START:END]) if t != "glyph"] != [
        (i,t,b) for i,t,b in rows if t != "glyph"
    ]:
        raise ValueError("A control or operand would change")
    with args.probe.open("xb") as file:
        file.write(candidate)
    print("Disposable renderer probe:", hashlib.sha256(candidate).hexdigest())

if __name__ == "__main__":
    main()

