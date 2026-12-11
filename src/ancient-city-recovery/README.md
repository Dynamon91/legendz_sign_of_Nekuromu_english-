# Recovered campaign: Ancient City and the fire scene

A continuous controller replay starts from the native post-Wyvern save,
leaves the rope caverns and Dwarf's Mine, crosses Kalahari East, and
enters the stone monument. The city saves normally and reopens after a
full restart. The Fire Crystal earned from Wyvern remains in Items.
No adapter or emulator state is needed for either replay.

- Renamed the arrival banner from **Ancient Town** to **Ancient City**
  to match the map and removed its duplicate Japanese subtitle.
  Matched entry frames change only the title bands; the field,
  inventory and native save match the control.
- On a separate cold Continue from the city battery, passed the stairs
  and fled the random Skeleton. The red fire scene and Wisp's English
  dialogue played normally and started the native Wisp encounter.
  Defeating Wisp was not part of this test.
- Cleaned the **Fortress** and **Lava** battle headers, retaining their
  original English art. The matched native Skeleton and Wisp intro
  frames differ only in the subtitle rectangle, from (0,24) to (37,44)
  inclusive. The rest of the scene and the dialogue frames match.

![Ancient City entry, fire scene and clean battle headers](../../preview/ancient-city-recovery-preview.png)

## Rebuild and replay

1. Rebuild the [recovered Wyvern victory candidate](../wyvern-victory-recovery/README.md).
2. Run `python rebuild_city_banner.py WYVERN.gba CITY.gba`: SHA-256
   `453489884c031edd652dc793d79d7767c440e87d189bb90939049eb587d18e3b`.
3. Run `python clean_city_battle_banners.py CITY.gba FINAL.gba`: SHA-256
   `310c4295247fd97da966521374b78cd5c979a993eedfa63382203118ca73f5e0`.
4. Use the [mGBA controller harness](../agadia-rescue-checkpoint/interactive.py),
   fixed epoch 1797111200 UTC, and the post-Wyvern native battery with
   `city-route.txt`. This was tested on WYVERN and CITY. Both output the
   same native file, SHA-256
   `6be668a75c4b7c3968ad0eb0bf80febde4e58f7b754cf5528a4374833d6458a4`.
5. Restart with that export using `city-cold.txt` on FINAL. Start a fresh
   process with the same battery and `fire-scene.txt` for the Skeleton,
   Wisp dialogue and opening battle frames. The fire route does not
   overwrite the pre-fight save.

No ROM, saved game, emulator state or public patch is included.

**Next milestone step:** Defeat Wisp and follow its clue toward Gray Cave.
