# Gray Cave: Gorgon and Wind Pendant

## What passed
- In desktop mGBA (libretro core, no adapter), continued from a native level-16 Gray Cave battery save, beat Gorgon on ordinary controls, and saw “Found: Fire Crystal” followed by the Wind Pendant story dialogue. Saved through the in-game menu. After a new emulator process loaded the battery save, the Key Items tab showed Wind Pendant and the ordinary Items tab showed three Fire Crystals (two before this fight).
- The level-16 anchor was earned via a native Surf Tor Auto-Quest and its 225 XP reward; no injected battle stats or story flags were used. The recorded Gorgon replay starts at the trained anchor, not at New Game.
- Separately, localized the entrance chest notice (“Stone Cure!”). The unmodified development build and the localized build produced byte-identical native 64 KiB battery exports from the same pickup replay. A cold Continue in the localized build showed one Stone Cure. The localization leaves the item count, chest behavior, and unrelated battle loot intact.

![Verified mGBA captures](../../screenshots/gray-cave-wind-pendant.png)

## Reproduction
Use the development build documented at [the prior Gray Cave checkpoint](../wisp-gray-cave-checkpoint/README.md), SHA-256 `0147b60fb38eb87e492f45f46d1f821e5adcbaed77a4ef29fff3c011e0c88a35`. Run `python localize_gray_chest.py BASE.gba OUT.gba`; output SHA-256 `43ff992e3b6dc60c4dcbf6cdc914aa977410e563973eb2cb8955dcc1f458a42b`. This is a guarded development overlay, not a standalone public patch.

Replace `@BATTERY@` in the input tapes with the corresponding local battery file. The Gorgon tape uses level-16 input SHA-256 `1d0b75767eb54c8ced4a8bd0681d591fc34fdd9acc064594066497e9cd1d0cbd` and fixed UTC epoch `1797119820`; the chest tape uses first Gray Cave arrival SHA-256 `1b41f2661812f605937c2486bca3d72f029d2d36cfb2dc2c2eca98ac099cf56b` and epoch `1797115740`. After each run the harness exports a native 64 KiB bank. For the cold checks, it was combined with the unchanged upper bank of that run's own input, not a different campaign. Matched chest exports SHA-256: `4490f832d4d7d8391e8b3edc72debf64994844e3a843c2c9aefa0a9878537864`. Post-Gorgon combined save SHA-256: `b92f5e2e32c97a662687a173a046b88ec724c513d150caf2f3f5359796ace1e7`. No ROMs or battery files are in this backup.

**Next step:** Test the Pendant against Muspel’s flames in Ancient City and cold-continue past the fire gate. Neither this gate nor a complete campaign run is verified here.
