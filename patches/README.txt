Legendz: Sign of Nekuromu | Ruby Crystal English Preview

Back up your in-game battery save. Apply to a clean Japanese
BLVJ rev. 0 dump, not a previous patched build:

  py bps_patch.py apply original.gba Legendz-Ruby-Crystal-English-Preview.bps Legendz-English.gba

Added 36 English pages from the Cloud Giant's Windhome quest,
including the Ruby Crystal gift, the forest warning, alternate
results and repeat directions. The short Auto-Quest nameplate
is now English. All pages passed layout checks at 240x160.

For Auto-Quests that finish across a restart, apply the optional
Flash Lab patch to the English ROM from the first command:

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Ruby-Crystal.bps Legendz-LAB.gba

Use a COPY of the battery save and begin the quest in the Lab.
The standard build cannot restore the returning Doll on a cold boot.

In mGBA, replayed the first Windhome route from Heat Bay that
also rescued Carbuncle, received the Ruby Crystal, and found it
in the Auto-Quest packing screen after restart. A later Windhome
trip gave repeat directions, not a second Crystal. Original
quest rules are unchanged. The Ruby Mountain summit is not yet
verified, and the natural Emerald Isles map-unlock chain
preceding this test route remains unverified.

Rebuild on the Gold Pit Mining English Preview ROM with Python,
Pillow, and Liberation Sans Regular:
  py build_crystal.py previous.gba output.gba --font /path/to/LiberationSans-Regular.ttf

No ROM, emulator, battery save or fixture is included.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
f0c510babf7b55565c82eb7b8da657d803c90c72146ba49fdc9762448cdb3d71  crystal.gba
bb45069c776bddb5062c1d5278d3e6db7d037505c3e4c30717fb0a9540a8ab61  crystal-lab.gba
