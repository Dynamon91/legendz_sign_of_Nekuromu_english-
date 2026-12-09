Legendz: Sign of Nekuromu | Soul Doll Details English Preview

Apply this cumulative English patch to your own clean Japanese BLVJ rev. 0
ROM, not to an older preview. Back up your in-game battery save first.

  py bps_patch.py apply original.gba Legendz-Soul-Doll-Details-English-Preview.bps Legendz-English.gba

Talisdam > Soul Doll > Details now shows Attack, Defense, Magic,
M Defense (Magic Defense), and Speed in English. The species header
is not part of this pass. The native numbers, portrait, stat formulas,
story gates, and save behavior are unchanged. The Details screen was
opened from the in-game menu in mGBA, and the pixel comparison found
changes only in the five label rows. Doll Care, the Skill List sort
hint, and the Giant Crab entry and Help screens were unchanged in the
checked frames.

OPTIONAL FLASH LAB. Use a copy of your battery save. Apply to the
cumulative English ROM from the first command, not the clean Japanese ROM.
The experimental reset code is not validated on hardware.

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Soul-Doll-Details-Bypass.bps Legendz-LAB.gba

No original ROM, emulator, battery save, or replay fixture is included.
To rebuild this pass from Talisdam Menu English Preview, run
build_details.py with Pillow and --font pointing at
DejaVuSansCondensed-Bold.ttf.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
7bcc40c8dd26fa28c638a196009b1743d15dc1215ab7a3a7c1890c9f2f84b64c  details.gba
a6fe81f6b7e8477b46f0bb17ec05156580a65b2964235b8c64ed7b8c0b4864bb  details-lab.gba
