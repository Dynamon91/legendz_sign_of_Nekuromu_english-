Legendz: Sign of Nekuromu | Dirge Mt and Pearl Clues English Preview

Back up your in-game battery save. Apply to a clean Japanese
BLVJ rev. 0 dump, not a previous patched build:

  py bps_patch.py apply original.gba Legendz-Dirge-Mt-and-Pearl-Clues-English-Preview.bps Legendz-English.gba

Translated 46 pages for the flower memorial and the Vampire's
Emerald Pearl clues. Both nameplates are in English. Nicknames,
original textbox timing, item rewards and quest logic are intact.

To finish Auto-Quests across a restart, apply the optional Flash Lab
patch to the cumulative English ROM from the first command:

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Dirge-Mt-and-Pearl-Clues.bps Legendz-LAB.gba

Use a COPY of the battery save and begin the quest in the Lab. The
standard build cannot restore the returning Doll on a cold boot.

In mGBA, reached the tested area through a disposable map fixture,
then played the native flower visits. Peryton appeared after the
third offering and gave a Platinum Stone. The Vampire gave the
island clue. Matched before/after runs produced byte-identical
saves. The normal route to unlock this part of the map and the
full Pearl-to-Ruby-Peaks trip were not verified in this pass.

Rebuild on the Capekeep Bridge English Preview ROM with Python,
Pillow, and Liberation Sans Regular:
  py build_pearl_clues.py previous.gba output.gba --font /path/to/LiberationSans-Regular.ttf

No ROM, emulator, battery save or fixture is included.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
17808971f922baa386c1c7ef211594ffee690f18154b1c4a65fbdb39fcf76dbb  final-clues.gba
83103329bb4a59883dce4115bf0a8daa7f8b3c4b534d526fd524b0ce7a8d317a  final-clues-lab.gba
