Legendz: Sign of Nekuromu | Soul Doll Species English Preview

Apply the cumulative patch to your own clean Japanese BLVJ rev. 0
ROM, not to an older preview. Back up your in-game battery save first.

  py bps_patch.py apply original.gba Legendz-Soul-Doll-Species-English-Preview.bps Legendz-English.gba

The Soul Doll Details species header now uses 189 width-checked
English labels. Longer names are shortened to fit the 12-cell
header. The starter shows "Command Hexa" during normal gameplay.
Six additional headers, including the 12-cell "Tornado King",
were checked with display-only fixtures. This is not a roster
unlock or a change to any creature's underlying data.

In mGBA, the live starter comparison changed only the title
pixels. The previous high-contrast stats are intact. The naming
screen, Doll Care, all four Skill List sorts, and Giant Crab and
Wisp battle captures were unchanged.

OPTIONAL FLASH LAB. Use a copy of your battery save. Apply to the
cumulative English ROM from the first command, not the clean Japanese ROM.
The experimental reset code is not validated on hardware.

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Soul-Doll-Species.bps Legendz-LAB.gba

No original ROM, emulator, battery save, or replay fixture is included.
To rebuild this pass from UI Readability Audit, use build_species.py
and the adjacent reborn_names.tsv label source.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
175c4f372ba51a631066329415e7747823c18ccdd1eb2e350db64a88437fb0b5  species.gba
9e119669368ca2b8750b86d3b440dcf828a510dcc4ffb9e6b011995285480624  species-lab.gba
