Legendz: Sign of Nekuromu | Pearl Dialogue Text Hotfix

Back up your in-game battery save. Apply to a clean Japanese
BLVJ rev. 0 dump, not a previous patched build:

  py bps_patch.py apply original.gba Legendz-Pearl-Dialogue-Text-Hotfix.bps Legendz-English.gba

Revised 18 pages in the flower memorial, Vampire directions,
Deep Sea diving, and Shoal tide dialogue. Fixed the line that
left the Doll nickname stranded, corrected the Vampire's jab
about his bats, and clarified where the low-tide window leads.
All revised dialogue uses the existing display space and timing.

To finish Auto-Quests across a restart, apply the optional
Flash Lab patch to the English ROM from the first command:

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Pearl-Dialogue-Text-Hotfix.bps Legendz-LAB.gba

Use a COPY of the battery save and begin the quest in the Lab.
The standard build cannot restore the returning Doll on a cold boot.

Rebuild on the Pearl Diving and Tides English Preview ROM
with Python, Pillow, and Liberation Sans Regular:
  py build_text_fix.py previous.gba output.gba --font /path/to/LiberationSans-Regular.ttf

No ROM, emulator, battery save or fixture is included.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
68346cf921725ae540b7b157f60696886a72719e5a8b210724ba02053bb224ee  fix.gba
d3f7de329f922a181ed7def36d5e665556de5bc78428af93ea3cb0f28bf62571  fix-lab.gba
