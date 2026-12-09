Legendz: Sign of Nekuromu | Field Locations English Preview

Apply the cumulative patch to your own clean Japanese BLVJ rev. 0
ROM, not to an older preview. Back up your in-game battery save first.

  py bps_patch.py apply original.gba Legendz-Field-Locations-English-Preview.bps Legendz-English.gba

The field Command menu now shows English location names below Coins.
All 87 location labels were localized. Long names are shortened only
on this screen to fit its native 12-cell row. Story dialogue, map IDs,
travel, rewards, and progression are unchanged. Other screens that
look up location names have not been updated by this patch.

Opened, closed, and reopened the Command menu in mGBA on the original
Middlesouth route. All 87 labels were exercised in the same native
renderer with display-only samples. In frame-matched comparisons no
pixels changed outside the location row. This is not a playthrough of
all 87 locations.

OPTIONAL FLASH LAB. Use a copy of your battery save. Apply to the
cumulative English ROM from the first command, not the clean Japanese ROM.
The experimental reset code is not validated on hardware.

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Field-Locations.bps Legendz-LAB.gba

No original ROM, emulator, battery save, or replay fixture is included.
To rebuild this pass from Inventory and Records English Hotfix, use
build_locations.py and locations.tsv. verify_labels.py checks paired
mGBA captures and 87 native-renderer samples.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
56e44e0eccc7210a3dd4ba63f351afec1ea2075cd184b5f48ee8a53eeda9794a  locations.gba
3e366b6559501efaa87e53f540b6baf7da7901dc35513f8faa30a2ad9db44259  locations-lab.gba
