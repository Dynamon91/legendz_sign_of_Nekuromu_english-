#!/usr/bin/env python3
"""Build the Rockwall recovery candidate from the clean cart and public preview."""
from argparse import ArgumentParser
from hashlib import file_digest
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from zipfile import ZipFile

SRC = Path(__file__).resolve().parents[1]
CLEAN = "aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556"
MEMBER = "Legendz-New-Game-Warning-English-Preview.bps"
FONT = Path("/usr/share/fonts/truetype/liberation2/LiberationSans-BoldItalic.ttf")
STAGES = (
    ("no-move-caption/localize_no_move.py", "5c292b18ce90da407ad21f07312761b9fcf88ca277d3e2cc7a5e44cb15235ad7", False),
    ("no-move-battle-qa/fit_caption.py", "e08c621601c8903accd92e9385dd64b3660065b88b7033a7e5a62c35905a14bc", True),
    ("seaside-recovery/rebuild_coastal.py", "e015bce0bc1a9d549debd9a859e774a4b0cb0601e9e4118006109b838baeb4bb", False),
    ("seaside-recovery/rebuild_attack_cues.py", "6530a3bfad74a45443d929118baba67e4e7769ad5076cdd11b8d02638d8c99bc", True),
    ("marinova-recovery/rebuild_midden_arrivals.py", "8f2b69aa854bf1fa1b9150b50b0da767e4462470d396b3de3d793a33cca1e2cb", False),
    ("rockwall-recovery/rebuild_temple.py", "ec8f9d25ad7b15e44b4cc2351d366f9fe89963d69e49e5ea8aba24bfee820741", False),
    ("rockwall-recovery/rebuild_chest_rewards.py", "f6d03d579ea036e412a0e840c0944b5e01d3e5870272ad13da0e31d71a4d4548", False),
)

def verify(file, expected):
    with file.open("rb") as f:
        actual = file_digest(f, "sha256").hexdigest()
    if actual != expected:
        raise ValueError(f"{file.name}: expected SHA-256 {expected}, got {actual}")

def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument("clean_rom", type=Path)
    p.add_argument("public_preview_zip", type=Path)
    p.add_argument("output", type=Path)
    p.add_argument("--font", type=Path, default=FONT)
    a = p.parse_args()
    if a.output.exists():
        p.error("output already exists")
    verify(a.clean_rom, CLEAN)
    with tempfile.TemporaryDirectory(prefix="legendz-recovery-") as work:
        work = Path(work)
        delta = work / MEMBER
        with ZipFile(a.public_preview_zip) as z, z.open(MEMBER) as src, delta.open("xb") as dst:
            shutil.copyfileobj(src, dst)
        current = work / "public.gba"
        subprocess.run([sys.executable, SRC/"bps_patch.py", "apply", a.clean_rom, delta, current], check=True)
        verify(current, "efd5c65c1829ee0fdbec50372d699f35480d6d83dbbb570555555d4ded43f6e2")
        for i, (builder, digest, uses_font) in enumerate(STAGES):
            next_file = work / f"{i}.gba"
            flags = ["--font", a.font] if uses_font else []
            subprocess.run([sys.executable, SRC/builder, current, next_file, *flags], check=True)
            verify(next_file, digest)
            current = next_file
        with current.open("rb") as src, a.output.open("xb") as dst:
            shutil.copyfileobj(src, dst)

if __name__ == "__main__":
    main()
