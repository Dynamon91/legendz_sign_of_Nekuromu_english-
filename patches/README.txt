Legendz: Sign of Nekuromu | Auto-Quest Readability Hotfix

Back up your in-game battery save. Apply to a clean Japanese
BLVJ rev. 0 dump, not a previous patched build:

  py bps_patch.py apply original.gba Legendz-Auto-Quest-Readability-Hotfix.bps Legendz-English.gba

The Auto-Quest results card uses bigger, bolder lettering for reward
names, destinations and outcomes. The 12 English diary openings use a
larger outlined font with the same line breaks, timing, and control codes.
Both fixes are limited to these screens. Some later dialogue is still
Japanese. This release does not change story gates or native rewards.

To finish Auto-Quests across a restart, apply the optional Flash Lab
patch to the cumulative English ROM from the first command:

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Auto-Quest-Readability.bps Legendz-LAB.gba

Use a COPY of the battery save and begin the quest in the Lab. The
standard build cannot restore the returning Doll on a cold boot.
The Lab uses 128 KiB flash and is still experimental on other
emulators, hardware, and untested save/reset combinations.

Verified with two Wind Lea quests and Clearbay Search Tip in mGBA.
Paired before/after runs with identical test clocks produced byte-for-
byte identical battery saves, including the second quest's level-up.

Rebuild on the previous Auto-Quest Rewards Preview main or Lab ROM
with Python, Pillow, and Liberation Sans Bold:
  py build_quest_readability.py previous.gba output.gba --font /path/to/LiberationSans-Bold.ttf

No ROM, emulator, battery save or fixture is included.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
6501bb11527685c5ace0650945974e81b42c9982d4f1e41fe688bba817f35053  big.gba
ac43b29d301e23e5705a4e2257c326437c38a67244276fccc6427a702bf919a3  big-lab.gba
