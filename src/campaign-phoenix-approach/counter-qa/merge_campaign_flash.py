#!/usr/bin/env python3
"""Build a test-only campaign with the verified 128 KiB Soul Doll backend."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path

PINS = (
    "a0c3ef00f252ed5ec943411a834422359c54edc2c1e1c60ada191d9eb093ac60",
    "e1ac0397a7f0dc3958277d32c9df6fe05bd7ee12b71bd889967b1844a369e8b5",
    "38c01bdb50ab73d2a76bf2e09e52fd316663e342ac07c1d6d1733b58e9cda6c6",
)


def integrate(ancestor, guarded, campaign):
    actual = tuple(sha256(b).hexdigest() for b in (ancestor, guarded, campaign))
    if actual != PINS:
        raise ValueError(f"Unexpected source image(s): {actual}")
    result = bytearray(campaign)
    for i, (base, fixed, current) in enumerate(zip(ancestor, guarded, campaign, strict=True)):
        if fixed != base:
            if current not in (base, fixed):
                raise ValueError(f"Soul Doll change overlaps the current campaign at {i:#010x}")
            result[i] = fixed
    return bytes(result)


if __name__ == "__main__":
    p = ArgumentParser(description=__doc__)
    for name in ("ancestor", "guarded", "campaign", "output"):
        p.add_argument(name, type=Path)
    a = p.parse_args()
    patched = integrate(*(q.read_bytes() for q in (a.ancestor, a.guarded, a.campaign)))
    with a.output.open("xb") as f:
        f.write(patched)
    print(sha256(patched).hexdigest())
