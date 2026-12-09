Legendz: Sign of Nekuromu | Auto-Quest Map English Preview

Apply the cumulative BPS patch to your own clean Japanese BLVJ rev. 0
ROM, not to an older preview. Back up your in-game battery save first.

  py bps_patch.py apply original.gba Legendz-Auto-Quest-Map-English-Preview.bps Legendz-English.gba

The Emerald Isles banner, all 73 site-card names, the four map commands,
and the Level, Time and Difficulty labels are in English. Some names are
shortened to fit the native eight-cell title. Quest levels, time, star
ratings, requirements, story flags, saves and rewards are unchanged.
This preview does not translate the other regional banner graphics or
claim that quests were finished across every map.

In mGBA, reached the map through the normal field Auto-Quest menu
without an adapter and moved from Wind Lea to Clearbay. Compared the
live command menu and both site cards against the previous patch, and
rendered all 73 labels in the original site-card renderer using display
samples. The samples do not represent 73 completed quests.

OPTIONAL FLASH LAB. Use a copy of your battery save. Apply to the
cumulative English ROM from the first command, not the clean Japanese ROM.
The experimental reset code is not validated on hardware.

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Auto-Quest-Map.bps Legendz-LAB.gba

No original ROM, emulator, battery save, or replay fixture is included.
Builders use Python, Pillow and DejaVu Sans Bold. Start with the verified
Field Locations English Preview ROM when running build_quest_map.py.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
2c2c16a384da010faea34323c91383c4855cd158889473cde51d19c4b8cea676  quest-map.gba
3f9c05f7531f188ff40b20a22670b5919c915857d8917a0c0c95e1bd87ee991f  quest-map-lab.gba
