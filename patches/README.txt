Legendz: Sign of Nekuromu | Inventory and Records English Hotfix

Apply the cumulative patch to your own clean Japanese BLVJ rev. 0
ROM, not to an older preview. Back up your in-game battery save first.

  py bps_patch.py apply original.gba Legendz-Inventory-and-Records-English-Hotfix.bps Legendz-English.gba

The mixed Japanese/English sort hint now reads "Sort:" on both Items
and Key Items. The Default, Category, and Name choices are unchanged.
The Soul Dolls, Training, and Auto-Quest Records tabs now show their
counts without the leftover Japanese counting suffixes. Counts, times,
stat formulas, item effects, and sort behavior are unchanged.

In mGBA, checked every inventory sort mode, switched between both
tabs, and compared the native-resolution menu captures. Only the sort
hint pixels changed. The four Records tabs were checked, including
the unchanged Battle tab. This is a menu cleanup, not a full inventory
catalog or late-game inventory audit.

OPTIONAL FLASH LAB. Use a copy of your battery save. Apply to the
cumulative English ROM from the first command, not the clean Japanese ROM.
The experimental reset code is not validated on hardware.

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Inventory-and-Records.bps Legendz-LAB.gba

No original ROM, emulator, battery save, or replay fixture is included.
To rebuild this pass from Support Effects English Preview, use
build_inventory.py.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
a1a9aa8a6340a63ed756204ae5cefe58a5dfdd8d1ffc9ab931f4af1774891bbe  inventory2.gba
b04385e7b6741ec82533fdd473e288510aedc1b9c826ce4845f3d5c7b533787d  inventory2-lab.gba
