Legendz: Sign of Nekuromu | Surf Tor Packing English Hotfix

Back up your in-game battery save. Apply to a clean Japanese
BLVJ rev. 0 dump, not a previous patched build:

  py bps_patch.py apply original.gba Legendz-Surf-Tor-Packing-English-Hotfix.bps Legendz-English.gba

The Emerald Pearl was not missing from the save. After
Spriggan lends it, choose Yes at "Bring an item?" when starting
Surf Tor, switch to Key Items, choose Emerald Pearl, then
confirm "Pack this item?" The monument still uses the original
quest rules; the patch translates the popup and explains packing
when the Pearl was left behind.

For Auto-Quests that finish across a restart, apply the optional
Flash Lab patch to the English ROM from the first command:

  py bps_patch.py apply Legendz-English.gba OPTIONAL-LAB-ONLY-Surf-Tor-Packing.bps Legendz-LAB.gba

Use a COPY of the battery save and begin the quest in the Lab.
The standard build cannot restore the returning Doll on a cold boot.

In mGBA, the Pearl lit the Surf Tor monument and opened Ruby Peaks.
The first Heat Bay expedition cleared and awarded 110 XP and a
Power Stone. These tests used a route descended from an earlier
disposable map access fixture. The Pearl was won, borrowed and
packed through the game's own menus; no item or unlock was injected.
As in the original, you may need another search if the expedition
doesn't reach the monument.

Rebuild on the Carbuncle and Gold Pit English Preview ROM
with Python, Pillow, and Liberation Sans Regular:
  py build_packing.py previous.gba output.gba --font /path/to/LiberationSans-Regular.ttf

No ROM, emulator, battery save or fixture is included.

SHA-256:
aff1d97032fa2a927ed71e44bf5b77fd281cb352159d580ff2ede96c778c5556  ../original.gba
9ac2fde700f57ff3d1fcb2c70f5bc6db4ca2879fce9ecec0915a362ffa7b922d  packing.gba
ab6addce0826ddce3ee31be702e05fa09b339370374ff617a76d75ddc27e4e50  packing-lab.gba
