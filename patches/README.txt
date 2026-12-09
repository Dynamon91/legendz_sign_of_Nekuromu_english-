Legendz: Sign of Nekuromu | Reborn Names English Preview

Apply this cumulative English patch to your own clean Japanese BLVJ rev. 0
ROM, not to an older preview. Back up your in-game battery save first.

  py bps_patch.py apply original.gba Legendz-Reborn-Names-English-Preview.bps Legendz-English.gba

This release adds 189 English creature-name entries to the Reborn
portrait nameplate. The number includes alternate forms and duplicate
game records. Long labels use short forms to fit the native nameplate.
Hexadragon appears as Hexa before the nickname is chosen.

The original creature table is unchanged. The English name lookup is
isolated to the Reborn portrait; creature rules, coin unlocks, saves,
and the campaign are untouched. Tested the native starter hatch through
naming and syncing in mGBA, with six additional display-only label
samples. Not every creature has been hatched and tested.

The editable Ally nickname and earlier Giant Crab display fix are
included. No original ROM, emulator, battery save, or replay fixture
is distributed.

OPTIONAL FLASH LAB. Use a copy of your battery save. Apply to the
cumulative English ROM from the first command, not the clean Japanese ROM.
The experimental reset code is not validated on hardware.

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Reborn-Names-Bypass.bps Legendz-LAB.gba

To rebuild this pass from Reborn Naming Hotfix, run build_reborn.py
on that exact preview.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
6ef25d137f050d79b2b6a84850d23f5fea2b1c88c10dd56fc625a29c5601f573  names.gba
19506de310e6047a922b43ad180e14d1c8d64c493fb73f61bd40248273a09352  names-lab.gba
