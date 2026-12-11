# Recovered campaign: Dwarf victory and Desert Path

The toy-free campaign replay used the saved Dwarf sighting in Nezad.
Ally healed with the first Spirit Dew, defeated the level-8 Dwarf,
earned 28 XP and reached level 7. The Dwarf's directions led to Desert
Path. A fresh mGBA process continued at the new location using the native
battery file only, with no loaded emulator state.

## Localization and QA

- Removed duplicate Japanese from the **Desert Path** and **Kalahari West**
  arrivals and the **Wasteland** battle header. Desert Path was checked in
  the continuous replay; the other two edits were guarded against the
  original asset rows.
- Four battle reward captions were seen in the Dwarf encounter: **Earth Card**
  in the final continuous replay; **Power Stone**, **Stone Cure** and
  **Silver Stone** in alternate timings from the same natural encounter.
  The patch touches the battle reward display only, not the drop odds,
  effects, field inventory or the campaign gate.
- Restored **Attack**, **Defense**, **Magic**, **M. Def.**, **Speed** and
  **Shift E** at level-up. All six were visually checked in the Dwarf
  reward sequence at native 240×160. The stock amounts and suffix are
  intact. HP was already English and was left alone.

![Screenshots of the Dwarf rewards, level-up and Desert Path](../../preview/desert-recovery-preview.png)

## Rebuild and replay

1. Build the [recovered Nezad ROM](../nezad-recovery/README.md).
2. Run `python rebuild_desert.py NEZAD.gba DESERT.gba`. Its SHA-256 is
   `fdc5b877dd429ff3f78e53dfb69d7260df698d517066bb6926edb8ae1dd292f1`.
3. Run `python localize_stat_labels.py DESERT.gba FINAL.gba`. Its SHA-256 is
   `b7f57d7b2a05750c2de91c35f0f8afa0bf8e3dc19affb8aa861fbfd7d8ae3792`.
4. Using the local mGBA 0.10.5 libretro capture harness and a fixed RTC
   (Unix epoch 1797111200, UTC), replace the battery placeholder in
   `desert-recovery-replay.txt` with the native Nezad sighting save.
   Replay on FINAL.gba. Save output from the recorded run: SHA-256
   `c7322f9f485b13efc3e617b71fdf279b23a463066ff7a1c87b48e9714eea5c2d`.
   Earlier runs rolled different rewards, so byte-for-byte save parity
   across builds is not claimed.
5. Exit the process and substitute the newly exported native save into
   `desert-cold.txt` for the restart check. The separate
   `drop-variants-qa.txt` timing probe expects a privately captured
   pre-final-turn checkpoint (Dwarf at 4 HP), not a campaign dependency.

No ROM, battery, emulator state or public release patch is included.

**Next milestone step:** Cross Desert Path, verify the cavern encounter,
and reach Dwarf's Mine.
