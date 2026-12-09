Legendz: Sign of Nekuromu | Soul Doll Traits English Preview

Apply the cumulative patch to your own clean Japanese BLVJ rev. 0
ROM, not to an older preview. Back up your in-game battery save first.

  py bps_patch.py apply original.gba Legendz-Soul-Doll-Traits-English-Preview.bps Legendz-English.gba

The later Soul Doll Details pages now have English headings for
support, resistance, quest style, personality, bond, Auto-Quest
and the moves lists. This includes 51 short support skill names,
30 resistance and trait values, the Help graphic, and the Help text
for Elem. Up and Clean. The other Help explanations are not all
translated. Native effects, counters, and creature stats are unchanged.

In mGBA, checked the pages and Help for Command Hexa and Skeleton,
including switching the equipped Doll. Tested the longest resistance
label in a display fixture. The first stat page was pixel-identical
to the previous preview.

OPTIONAL FLASH LAB. Use a copy of your battery save. Apply to the
cumulative English ROM from the first command, not the clean Japanese ROM.
The experimental reset code is not validated on hardware.

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Soul-Doll-Traits.bps Legendz-LAB.gba

No original ROM, emulator, battery save, or replay fixture is included.
To rebuild this pass from Reborn Training Bonus English Preview, use
build_traits.py with Pillow and --font pointing at DejaVuSansCondensed-Bold.ttf.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
892973d1cf3d4b70871317e7fb6615657972f8a0def9e656d73ea0c1dc025a94  traits.gba
b002a2e71f890af3f794e9cf727244b9c394710c04dfd905aa411babf995d1a2  traits-lab.gba
