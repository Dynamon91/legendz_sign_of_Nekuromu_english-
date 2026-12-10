#!/usr/bin/env python3
"""A/B QA only: inject the original named Doll into a disposable mGBA state.

Never apply to a player's save. This only tests the missing-RAM hypothesis;
it does not repair ownership, create a Doll on disk, or change the ROM.
"""
import argparse
from hashlib import sha256
from pathlib import Path

LINK = 0x21000 + 0x3fbc0
NAME = 0x21000 + 0x389d8
ALLY = bytes.fromhex("a400e002e002ed02")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("named_state", type=Path, help="frame 27850 of the pinned Reborn run")
    parser.add_argument("prompt_state", type=Path, help="frame 2225 capture of Ally's first Auto-Quest")
    parser.add_argument("output", type=Path, help="new diagnostic state file")
    a = parser.parse_args()
    named = a.named_state.read_bytes()
    prompt = a.prompt_state.read_bytes()
    assert len(named) == len(prompt) == 462912, "Unexpected mGBA state version"
    assert named[NAME:NAME+8] == prompt[NAME:NAME+8] == ALLY
    # Match the native Doll identity and basic header before copying.
    assert named[NAME-16:NAME] == prompt[NAME-16:NAME]
    assert prompt[LINK:LINK+128] == b"\xff"*128
    payload = named[LINK:LINK+128]
    assert payload[:4] == bytes.fromhex("db2c26a8") and payload[4:8] == payload[:4]
    with a.output.open("xb") as out:
        out.write(prompt[:LINK]+payload+prompt[LINK+128:])
    print("Diagnostic Doll payload SHA-256:", sha256(payload).hexdigest())


if __name__ == "__main__":
    main()
