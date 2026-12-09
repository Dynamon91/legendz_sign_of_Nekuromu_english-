Legendz: Sign of Nekuromu | Gold Pit Mining English Preview

Back up your in-game battery save. Apply to a clean Japanese
BLVJ rev. 0 dump, not a previous patched build:

  py bps_patch.py apply original.gba Legendz-Gold-Pit-Mining-English-Preview.bps Legendz-English.gba

Added 10 English Gold Pit pages and an English Carbuncle
nameplate for Auto-Quest. All 10 text layouts were reviewed
at the original 240x160 resolution.

From Heat Bay, choose Windhome. The route crosses Dry Dune.
At Bring an item?, choose Yes and pack Quest Tonic from the
Items tab so you can help Carbuncle. Dry Dune is a stop along
the route, not a standalone destination.

For Auto-Quests that finish across a restart, apply the optional
Flash Lab patch to the English ROM from the first command:

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Gold-Pit-Mining.bps Legendz-LAB.gba

Use a COPY of the battery save and begin the quest in the Lab.
The standard build cannot restore the returning Doll on a cold boot.

In the mGBA test, Carbuncle took the tonic and opened Gold Pit.
The same route without a drink left it locked. The first Gold
Pit quest returned 360 XP without finding a gem. The successful
mining dialogue was checked for display, not triggered in this run.

Rebuild on the Surf Tor Packing English Hotfix ROM with Python,
Pillow, and Liberation Sans Regular:
  py build_gold.py previous.gba output.gba --font /path/to/LiberationSans-Regular.ttf

No ROM, emulator, battery save or fixture is included.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
bd14f6fb39183352f796293e2ae6441a98e9d40df141cc0add65dae08ccac7ba  gold-final.gba
e03c9fec650926c205cf4a1f830d59d9e04740d8ec2fb1a3450bb8b2bc6226ba  gold-final-lab.gba
