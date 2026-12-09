Legendz: Sign of Nekuromu | Soul Doll Readability Hotfix

Apply this cumulative English patch to your own clean Japanese BLVJ rev. 0
ROM, not to an older preview. Back up your in-game battery save first.

  py bps_patch.py apply original.gba Legendz-Soul-Doll-Readability-Hotfix.bps Legendz-English.gba

The five stat labels on Talisdam > Soul Doll > Details now use solid
white, hand-drawn pixel letters with dark outlines. The native numbers,
portrait, and species header are unchanged. In mGBA, opening, closing,
and reopening Details changed only the stat label graphics. This
hotfix supersedes the Soul Doll Details English Preview.

OPTIONAL FLASH LAB. Use a copy of your battery save. Apply to the
cumulative English ROM from the first command, not the clean Japanese ROM.
The experimental reset code is not validated on hardware.

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Soul-Doll-Readability.bps Legendz-LAB.gba

No original ROM, emulator, battery save, or replay fixture is included.
To rebuild this pass from Talisdam Menu English Preview, run
build_stat_contrast.py with Pillow installed.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
b0a164a531a32223658c586b8f1d1746c297199826f3f24959b29a7e4adf611c  contrast.gba
96327671aab495b34b35917a0a37d297466677939288e0b45151320e9c8dc976  contrast-lab.gba
