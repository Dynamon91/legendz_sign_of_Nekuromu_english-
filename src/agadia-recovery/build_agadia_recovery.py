#!/usr/bin/env python3
"""Build the verified Agadia checkpoint from the Centaur road candidate."""
from argparse import ArgumentParser
from hashlib import file_digest
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
BASE = "7851542ecee171006dfc0851e936ddf586cafb05e72ab9bbce1a1f23ebbe3092"
STEPS = (
    ("rebuild_battle_help.py", "1e06651fe7a5808292b85a7bdf06368bc80a1712b094eabacf71b76dc4ef8864"),
    ("rebuild_chief.py", "f4bc4ac8b9a9d2428d7a6c416091afab9536c19821f78c51b29ac21ff1dcacfa"),
    ("rebuild_flame_card.py", "f0ed60d423609fa67446801676f4b50648fa946c2ef612c2a71eeca9d2d6707b"),
)

def check(path, want):
    with path.open('rb') as f:
        if file_digest(f,"sha256").hexdigest()!=want:
            raise ValueError(f"{path.name}: unexpected ROM checksum")

def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument("centaur_road",type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    if a.output.exists(): p.error("output already exists")
    check(a.centaur_road,BASE)
    with tempfile.TemporaryDirectory(prefix="legendz-agadia-") as work:
        src=a.centaur_road
        for builder,expected in STEPS:
            next_file=Path(work)/f"{builder}.gba"
            subprocess.run([sys.executable,ROOT/builder,src,next_file],check=True)
            check(next_file,expected)
            src=next_file
        with src.open('rb') as f, a.output.open('xb') as out:
            shutil.copyfileobj(f,out)

if __name__ == "__main__":
    main()
