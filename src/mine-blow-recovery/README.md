# Recovered campaign: Blow crystal and mine chests

The recovered mine-entrance battery continues through the rope rooms to
the outdoor blue crystal without the adapter. The game adds **Blow** to
the move list. Save and restart mGBA 0.10.5, open Talisdam → Skills →
Skill List and switch the sort to Element. Blow is present. The same
native export was reproduced on the final candidate and the incoming
mine build.

## Chest localization and QA

- The lower rope terrace has two chests. In separate controller-only
  branches from the same crystal battery, the western chest awarded
  **one Aroma Dew**, and the eastern chest awarded **one Mystic Vial**.
  Both English pickup captions render at 240×160 and match Inventory.
- Both chests were saved and cold-continued from the actual mGBA exports.
  The selected item remained in inventory. In a separate disposable
  run, Use consumed Mystic Vial and refilled Ally's HP bar. The saved
  route checkpoint retains the unused Vial.
- The display hook matches only item IDs 5 and 9 in the field pickup
  script family and preserves the native item properties. Paired
  pre-pickup QA replays from each matching encounter state produced
  identical inventory screenshots and identical battery bytes across
  control and localized builds. The continuous replays and restart
  tapes do not use states.
- The equipped-move screen's Japanese species heading and the mine boss
  are not covered by this checkpoint.

![Native mGBA screenshots](../../preview/mine-blow-recovery-preview.png)

## Rebuild and replay

1. Rebuild the [recovered Dwarf's Mine candidate](../desert-mine-recovery/README.md).
2. Run `python rebuild_mystic_vial.py MINE.gba VIAL.gba`; SHA-256
   `11581d605205bb26f1c8cbc1d17e80fb06b63f1c272fb2d7721dcf12ef126533`.
3. Run `python rebuild_aroma_dew.py VIAL.gba FINAL.gba`; SHA-256
   `877ab5175b806e7cf030ba38962eb8a1011a3d9315d336cd02e127c74f55e3b7`.
4. Use the [mGBA controller harness](../agadia-rescue-checkpoint/interactive.py)
   and the [fixed clock](../seaside-recovery/README.md) at epoch 1797111200
   UTC. Substitute the corresponding private native battery path on the
   first line of each tape. Start with `blow-replay.txt` from the exact
   mine-entrance battery, then use its export with `blow-cold.txt`.
5. Start `vial-proof-replay.txt` and `aroma-proof-replay.txt` independently
   from the Blow battery. Run `chest-cold.txt` from each output in a fresh
   process. `vial-use.txt` is an optional use test on a copy of the Vial
   battery; it does not save over the checkpoint.

| Native export | SHA-256 |
| --- | --- |
| Crystal (Blow) | `cb8a51d277d25c87bd917875ca844f2449bbb3ccc5cb52421abdea80b8062171` |
| Aroma Dew | `66cb63521185f8be9b5c9d0ca74e7ef9f6ec3f2a3c2d561bffe106a3359b8dba` |
| Mystic Vial | `33491d87732b72f607b5adc73437a80b783ce62130317f625225c83a80668785` |

No ROM, battery, emulator state or public release patch is included.

**Next milestone step:** Check the Ward Stone chest and take the lower
mine exit toward Wyvern.
