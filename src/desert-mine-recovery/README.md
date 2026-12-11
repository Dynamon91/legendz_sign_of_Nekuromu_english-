# Recovered campaign: Desert Path cavern and Dwarf's Mine

A native mGBA 0.10.5 controller replay from the recovered Desert Path
battery reached level-8 Humbaba, won with Ally and displayed **36 XP**.
The chest route continued past the encounter and opened the ledge chest.
It awarded **one Element Orb**. The southwestern trail through Kalahari
East reached **Dwarf's Mine** without requesting the adapter. A native
Save cold-continued inside the mine in a new emulator process; the Orb
was still in Items. The continuous route and restart tapes use native
batteries, not emulator states.

## Localization and QA

- The field pickup now says **Element Orb**, matching Items. The guarded
  hook changes only the name displayed for item 12 in the field pickup
  script family. A separate paired pickup from the same natural chest
  approach produced identical inventory frames and battery exports.
- Reapplied the duplicate Japanese subtitle removals in **Kalahari East**
  and **Dwarf's Mine**. Both banners were checked in-game at native
  240×160, with their original English titles retained.
- The defeat branch was not reverified on this recovered build and is
  unchanged. The mine's boss isn't part of this checkpoint.

![Native mGBA screenshots](../../preview/desert-mine-recovery-preview.png)

## Rebuild and replay

1. Rebuild the [recovered Desert Path ROM](../desert-path-recovery/README.md).
2. Run `python rebuild_cavern.py DESERT.gba CAVERN.gba`. Its SHA-256 is
   `5da36df67364c064a8981c3773006837747bb12602f3461ff48d43fa3d8d0509`.
3. Run `python rebuild_mine_arrivals.py CAVERN.gba MINE.gba`. Its SHA-256 is
   `e54f61b96a4ff9adfb917cbeda71c85692415f1aad5ca7c5453a83c3db8c471a`.
4. Use the [mGBA controller harness](../agadia-rescue-checkpoint/interactive.py)
   and the [fixed clock](../seaside-recovery/README.md) at epoch 1797111200
   UTC. Start `humbaba-replay.txt` and `orb-replay.txt` independently
   from the Desert Path battery. The latter saves at the Orb chest:
   SHA-256 `22b004ae70d523756e6b50f8436eede8c95ca2ec30a55e9ad5c462edaa227f4b`.
5. Start `mine-replay.txt` from that chest battery. It produces the unmodified
   native mine export: SHA-256
   `b24a26c8dea5df81548187788286f4d0cf93f50d7614d7ed014f1289f784fe8d`.
   Use that output in a fresh process with `mine-cold.txt` to verify
   the location and inventory.

No ROM, battery, emulator state or public release patch is included.

**Next milestone step:** Follow the mine ropes, learn Blow at the crystal,
and verify that it survives a restart.
