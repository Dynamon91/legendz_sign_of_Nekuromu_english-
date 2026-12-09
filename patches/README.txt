Legendz: Sign of Nekuromu | Battle Names English Preview

Apply this cumulative English patch to the clean Japanese BLVJ rev. 0
ROM, not to an older preview. Back up your in-game battery save first.

  py bps_patch.py apply original.gba Legendz-Battle-Names-English-Preview.bps Legendz-English.gba

This release adds 188 localized name entries to the battle HUD and
entrance ticker. Alternate forms and duplicate game records are included
in the count; it is not a count of distinct creatures. Short forms follow
the native eight-character nameplate budget.

Reached a natural Wisp encounter in mGBA and checked both the entrance
and the nameplate. Six other names were checked with temporary display-only
fixtures. The preview screenshots show the real Wisp encounter, not a fixture.
Not every enemy has been fought and link battle behavior was not tested.

These are two isolated battle lookups; the original creature table,
dialogue, roster menus, battle rules, and saved data are unchanged.
The Giant Crab encounter matched the previous preview frame for frame
at the sampled entrance and command screens.

OPTIONAL FLASH LAB. Use a copy of your battery save. Apply to the
cumulative English ROM from the first command, not the clean Japanese ROM.
The experimental reset code is not validated on hardware.

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Battle-Names-Bypass.bps Legendz-LAB.gba

No original ROM, emulator, battery save, or replay fixture is included.
To rebuild this pass from Battle Messages English Preview, run
build_enemy_names.py on that exact preview.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
f03dbaefb8c56169020f57fcacff30fd31ffee559fb334d3879f8d0de269af83  enemy.gba
dcd364eae605bf483bc9680d59b54228bec83c103f5e20f50a5b06184f2b254a  enemy-lab.gba
