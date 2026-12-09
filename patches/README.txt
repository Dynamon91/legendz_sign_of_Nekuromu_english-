Legendz: Sign of Nekuromu | Battle Cues English Preview

Apply this cumulative English patch to your own clean Japanese BLVJ rev. 0
ROM, not to an older preview. Back up your in-game battery save first.

  py bps_patch.py apply original.gba Legendz-Battle-Cues-English-Preview.bps Legendz-English.gba

Updated three baked-in graphics: the two in-battle Help labels and the
field encounter warning, which now reads "Enemy spotted!" The original
button icons, controls, encounter timing, and battle behavior are
unchanged. In mGBA, both Help panels opened with R, and the encounter
warning led to the same natural Wisp battle. Frame-matched comparisons
showed changes only in the label areas. The previous translations and
Lindblum graphics fix are included.

OPTIONAL FLASH LAB. Use a copy of your battery save. Apply to the
cumulative English ROM from the first command, not the clean Japanese ROM.
The experimental reset code is not validated on hardware.

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Battle-Cues-Bypass.bps Legendz-LAB.gba

No original ROM, emulator, battery save, or replay fixture is included.
To rebuild this pass from Battle Names English Preview, run build_cues.py
with Pillow and --font pointing at DejaVuSansCondensed-BoldOblique.ttf.
Applying the BPS needs no third-party packages.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
ac6ddce9e530b0e41bb6a6cd6c63c57a4748dc419e0e9b13c44d86aeabe6b505  final.gba
5d2589a787fab2903c4c58e4682a428e37b2b8e5662d43f136603280a6cfbdaf  final-lab.gba
