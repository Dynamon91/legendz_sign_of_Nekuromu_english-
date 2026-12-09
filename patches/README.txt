Legendz: Sign of Nekuromu | Reborn Training Bonus English Preview

Apply the cumulative patch to your own clean Japanese BLVJ rev. 0
ROM, not to an older preview. Back up your in-game battery save first.

  py bps_patch.py apply original.gba Legendz-Reborn-Training-Bonus-English-Preview.bps Legendz-English.gba

The Japanese Pop-up during an extra Reborn hatch now reads
"Pod Training Bonus!" in the original cyan and gold palette.
Its timing, animation, and bonus calculations are unchanged.

Replayed the adapter-free Skeleton hatch in mGBA. Compared 10
frames around the banner animation; differences were confined to
the banner, including while it moved. Then entered the nickname
and reached "Game data saved." The naming and sync captures matched
the previous patch.

OPTIONAL FLASH LAB. Use a copy of your battery save. Apply to the
cumulative English ROM from the first command, not the clean Japanese ROM.
The experimental reset code is not validated on hardware.

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Reborn-Training-Bonus.bps Legendz-LAB.gba

No original ROM, emulator, battery save, or replay fixture is included.
To rebuild this pass from Reborn Graphics Hotfix, use build_reborn_bonus.py
with Pillow and --font pointing at DejaVuSansCondensed-BoldOblique.ttf.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
f8d3bfcd1b8bc0b808bf208cbbe364613a4717ffa818889c2db94824ad647b3e  bonus.gba
44032539c9b7b6495ec62847a4a9060f452ee7a40c24a59b9061edeb913f135d  bonus-lab.gba
