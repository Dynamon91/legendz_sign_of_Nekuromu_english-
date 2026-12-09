Legendz: Sign of Nekuromu | Giant Crab Display Hotfix

Apply this cumulative English patch to your own clean Japanese BLVJ rev. 0
ROM, not to an older preview. Back up your in-game battery save first.

  py bps_patch.py apply original.gba Legendz-Giant-Crab-Display-Hotfix.bps Legendz-English.gba

Fixes two display issues reproduced during the Giant Crab fight:
- Both English Help labels sit above the gold menu trim; letters no
  longer get cut off.
- The entrance banner reads "Giant Crab appears!" with normal spacing.
  The compact "G. Crab" name above the enemy's HP bar is unchanged.

I opened both Help panels with normal input and played through the
Giant Crab fight to the island in mGBA. The crab's original art and
combat rules are unchanged. The natural Wisp entrance and battle-menu
test frames still match the previous preview pixel for pixel.

OPTIONAL FLASH LAB. Use a copy of your battery save. Apply to the
cumulative English ROM from the first command, not the clean Japanese ROM.
The experimental reset code is not validated on hardware.

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Giant-Crab-Hotfix-Bypass.bps Legendz-LAB.gba

No original ROM, emulator, battery save, or replay fixture is included.
To rebuild this pass from Battle Cues English Preview, run
build_crab_fix.py with Pillow, --small-font DejaVuSansCondensed-BoldOblique.ttf,
and --large-font DejaVuSans-BoldOblique.ttf.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
7e87927cee343e80cb5660cfae8b062fb66b7dce2cabf32d0612bebb587603c4  crab.gba
4bc45d24fad9c801974231424e0301acc8425a48ba9420af210baccf115f66be  crab-lab.gba
