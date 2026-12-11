# Recovered campaign: Wisp defeated and Gray Cave reached

Starting with the recovered Ancient City battery, level-7 Ally equipped
**Flood** via Talisdam → Skills → Reorder. Sorting by Element put Flood
first on the learned-move list. The equipped move persisted through
a native Save and a fresh mGBA process. In the native Wisp encounter,
Ally used Flood and one Dew Vial, won without the Soul Doll Adapter,
reached level 8, and received one **Magic Stone**. Wisp named Gorgon in
Gray Cave and explained how the Wind Pendant puts out Muspel’s flames.

A separate cold process followed the river route into Gray Cave.
Native Save and a further restart opened inside the cave with level-8
Ally, 100 coins, the earlier Fire Crystal and the Magic Stone retained.
The Wind Pendant has not yet been obtained on this recovery.

## English changes and checks

- The victory ticker now says **New move!**; the battle-only Found
  label reads **Magic Stone**, matching the Items menu. It does not
  change the inventory name table or RNG/drop tables.
- The player’s Reborn hint is now in English. Its original two lines,
  page break and dismissal behavior remain. The matched first page
  changes only the text box at (72,122)–(206,149) inclusive.
- Removed the duplicate Japanese Gray Cave subtitle without changing
  the original English banner. The matched overlay changes only
  (124,146)–(222,159) inclusive. The field is pixel-identical and a
  separate same-input Gray Cave test with a Flame Card yielded
  byte-identical campaign saves before and after the banner fix.
- One frame of ordinary input timing before dismissing the new-move
  ticker reproduces the natural Magic Stone drop on the final build.
  Another timing produced a Flame Card. Victory exports from the old
  and final builds are not asserted byte-identical.
- These are desktop mGBA native 64 KiB campaign tests, not a full Doll
  persistence or phone-emulator test. No public patch was changed.

![Flood, Wisp victory, the reward, and the Gray Cave restart](../../preview/wisp-gray-cave-recovery.png)

## Rebuild and replay

Start with the exact [Ancient City recovery build](../ancient-city-recovery/README.md)
and its native Ancient City export. Use the same mGBA 0.10.5 libretro core,
fixed UTC epoch 1797111200, Pillow, GCC, and DejaVu Sans Condensed Bold.
Run `bash verify-replays.sh CITY.gba CITY.sav mgba_libretro.so DejaVuSansCondensed-Bold.ttf`.
The script rebuilds and checks the final development ROM, then runs the
four tapes in fresh processes. No emulator state is used.

| Stage | Expected SHA-256 |
| --- | --- |
| Ancient City input ROM | `310c4295247fd97da966521374b78cd5c979a993eedfa63382203118ca73f5e0` |
| English battle reward ROM | `4eff8e37996e32ca8cd0433d74ba1380b69a8bca423e0a26bc93e3ca4be86284` |
| English Reborn hint ROM | `cbceab35f077bc7d2088524ea6e9a1f8ecb0996dd29e6952414ef051217796d9` |
| English Gray Cave ROM | `48126203b8097d40b78bd43395435c50864cadcb0dc28041e8f96f8a685a2f0f` |
| Native Ancient City input battery | `6be668a75c4b7c3968ad0eb0bf80febde4e58f7b754cf5528a4374833d6458a4` |
| Native Flood loadout battery | `c66c5cd9c7a85e2c6a48b033887fde72eb15392c9ed4aa3af286bddcdfaa564e` |
| Native Wisp victory battery | `278c44bde25b567fdd050a631dcd0c8c331a3e4089d17c8719e109432c3180f2` |
| Native Gray Cave battery | `bf71075052df9a0100341764d77719589f1cfb7423f9ad597794389c32ab0036` |

No ROM, saved game, emulator state or public patch is included.

**Next milestone step:** Defeat Gorgon, verify the Wind Pendant survives
a restart, then test the flame gate without the adapter.
