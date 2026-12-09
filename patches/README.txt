Legendz: Sign of Nekuromu | Pearl Diving and Tides English Preview

Back up your in-game battery save. Apply to a clean Japanese
BLVJ rev. 0 dump, not a previous patched build:

  py bps_patch.py apply original.gba Legendz-Pearl-Diving-and-Tides-English-Preview.bps Legendz-English.gba

Translated 29 Auto-Quest pages for diving, found items, and the
Shoal cave tide clues. Original dialogue timing, nickname
substitution and quest logic are intact. The guide now explains
low tide in English: 15:00 to 19:59.

To finish Auto-Quests across a restart, apply the optional Flash Lab
patch to the cumulative English ROM from the first command:

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Pearl-Diving-and-Tides.bps Legendz-LAB.gba

Use a COPY of the battery save and begin the quest in the Lab. The
standard build cannot restore the returning Doll on a cold boot.

Matched mGBA cold returns from Deep Sea and Fiendkey produced
byte-identical battery saves. The Deep Sea no-find scene ran live.
A disposable map fixture opened those sites; no rewards or items
were injected. All 29 text layouts were checked at 240x160.
Successful dives and the tide branches were checked for display
only, not reached on the normal route in this pass.

Rebuild on the Dirge Mt and Pearl Clues English Preview ROM
with Python, Pillow, and Liberation Sans Regular:
  py build_pearl_diving.py previous.gba output.gba --font /path/to/LiberationSans-Regular.ttf

No ROM, emulator, battery save or fixture is included.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
2de4c2a1fb91c6fdc30d83ef36be6376697c49b336b59332ea0c45431d32f628  diving.gba
a7a95d9c1be1a42e2d11a0787a0187269d5cfb50f54437226224ac083f6d9044  diving-lab.gba
