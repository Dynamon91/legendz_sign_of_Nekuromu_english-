Legendz: Sign of Nekuromu | Carbuncle and Gold Pit English Preview

Back up your in-game battery save. Apply to a clean Japanese
BLVJ rev. 0 dump, not a previous patched build:

  py bps_patch.py apply original.gba Legendz-Carbuncle-and-Gold-Pit-English-Preview.bps Legendz-English.gba

Translated 23 pages from Carbuncle's desert rescue, including
the Quest Tonic and Gold Pit instructions. All pages passed
layout checks at 240x160 using temporary display fixtures.
The native rescue and Gold Pit unlock still need a live test.

For Auto-Quests that finish across a restart, apply the optional
Flash Lab patch to the English ROM from the first command:

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Carbuncle-and-Gold-Pit.bps Legendz-LAB.gba

Use a COPY of the battery save and begin the quest in the Lab.
The standard build cannot restore the returning Doll on a cold boot.

Known issue: the Flash Lab test earned the Emerald Pearl and
played Spriggan's loan dialogue, but Surf Tor's monument later
used the missing-item branch. It also happened when starting
at Surf Tor on a disposable copy immediately after the loan.
The cause isn't confirmed; this release doesn't bypass the gate.

Rebuild on the Emerald Pearl and Anna English Preview ROM
with Python, Pillow, and Liberation Sans Regular:
  py build_carbuncle.py previous.gba output.gba --font /path/to/LiberationSans-Regular.ttf

No ROM, emulator, battery save or fixture is included.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
17c41fc1064a511cc775be57205952265ba207ca3126f551bb967d3f4fc541f3  desert.gba
18a501cf12b3ae94f170be2be7390f05ad5d08df3d838cac2ab2a76ebd2237d1  desert-lab.gba
