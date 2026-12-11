#!/usr/bin/env python3
"""Extend the pinned Rockwall recovery build through the Agadia road."""
from argparse import ArgumentParser
from hashlib import file_digest
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
BASE = "f6d03d579ea036e412a0e840c0944b5e01d3e5870272ad13da0e31d71a4d4548"
STEPS = (
    ("rebuild_battle_items.py", "1a4608ee0da520bc04d4ff6eeb4c0dfc978d80f03420aa50e86dac347d44d1f9"),
    ("rebuild_odo.py", "1c7cd09032a22b31a194e18ca23129dcd366869db837e4a7eb77684b5ad89c82"),
    ("rebuild_agadia_arrivals.py", "7851542ecee171006dfc0851e936ddf586cafb05e72ab9bbce1a1f23ebbe3092"),
)
def check(path, want):
    with path.open('rb') as f:
        if file_digest(f,"sha256").hexdigest()!=want:
            raise ValueError(f"{path.name}: unexpected ROM checksum")

def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument("rockwall",type=Path)
    p.add_argument("output",type=Path)
    p.add_argument("--through-lighthouse",action="store_true",help="Stop before the road arrival labels.")
    a=p.parse_args()
    if a.output.exists(): p.error("output already exists")
    check(a.rockwall,BASE)
    with tempfile.TemporaryDirectory(prefix="legendz-centaur-") as work:
        src=a.rockwall
        for builder,expected in STEPS[:2] if a.through_lighthouse else STEPS:
            next_file=Path(work)/f"{builder}.gba"
            subprocess.run([sys.executable,ROOT/builder,src,next_file],check=True)
            check(next_file,expected)
            src=next_file
        with src.open('rb') as f, a.output.open('xb') as out:
            shutil.copyfileobj(f,out)

if __name__ == "__main__":
    main()
