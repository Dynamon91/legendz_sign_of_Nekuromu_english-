Legendz: Sign of Nekuromu | Auto-Quest Regions English Preview

Apply the cumulative BPS patch to your own clean Japanese BLVJ rev. 0
ROM, not to an older preview. Back up your in-game battery save first.

  py bps_patch.py apply original.gba Legendz-Auto-Quest-Regions-English-Preview.bps Legendz-English.gba

Ruby Peaks and Sky Island now join Emerald Isles in English, completing
the three Auto-Quest region banners. The map, fonts outside the banners,
star ratings, unlock conditions, saves, and rewards are unchanged.
All 73 prior site names and map commands are included.

mGBA verification: opened the regular Emerald Isles map with no adapter.
Ruby Peaks and Sky Island were displayed with their actual native sprite
layouts and palettes in display-only samples. Nine matched frame pairs
showed no differences outside the banners. Campaign travel to the later
regions and quest completion were not tested.

OPTIONAL FLASH LAB. Use a copy of your battery save. Apply to the
cumulative English ROM from the first command, not the clean Japanese ROM.
The experimental reset code is not validated on hardware.

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Auto-Quest-Regions.bps Legendz-LAB.gba

No original ROM, emulator, battery save, or replay fixture is included.
To rebuild this pass from Auto-Quest Map English Preview, use
build_region_banners.py with Python, Pillow and DejaVu Sans Bold.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
5c31ec0bf94b0dc2f42e074a3d599ec7f682edbbb08c475c9f619170b33efcc9  regions.gba
4d117c7c6938b69c68219e4da0824f31e944cf6218a4c745dae789731a734cb7  regions-lab.gba
