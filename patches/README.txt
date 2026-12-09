Legendz: Sign of Nekuromu | Spriggan and Scylla English Preview

Back up your in-game battery save. Apply to a clean Japanese
BLVJ rev. 0 dump, not a previous patched build:

  py bps_patch.py apply original.gba Legendz-Spriggan-and-Scylla-English-Preview.bps Legendz-English.gba

Translated 56 Auto-Quest pages for Spriggan's request, Scylla's
surrender, and the Emerald Pearl loan. Added the English
Spriggan and Scylla nameplates for Auto-Quest only.

To finish Auto-Quests across a restart, apply the optional
Flash Lab patch to the English ROM from the first command:

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Spriggan-and-Scylla.bps Legendz-LAB.gba

Use a COPY of the battery save and begin the quest in the Lab.
The standard build cannot restore the returning Doll on a cold boot.

In mGBA, reached Spriggan in Calm Lea, then fought Scylla in
Dark Sea. A disposable map fixture opened the route. The Dark
Sea attempt failed and gave 330 XP, not the Pearl. Matching
before-and-after saves were identical. The successful recovery
and loan were reviewed for text display only, not verified live.
Other scrolling diary lines still need translation.

Rebuild on the Pearl Dialogue Text Hotfix ROM with Python,
Pillow, and Liberation Sans Regular:
  py build_spriggan.py previous.gba output.gba --font /path/to/LiberationSans-Regular.ttf

No ROM, emulator, battery save or fixture is included.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
47aac381da32f233be555199a4b9175e3b2a80a1ca91e36b7d100646a07ee3b5  pearl-final.gba
5ddc7aaf827167e2fb632be9d01eaea6521180582c2cab3247f62ecb3a00462d  pearl-final-lab.gba
