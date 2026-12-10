# Unified copy-only upgrade of older Doll saves

The portable Python 3 tool now handles **ten independently
verified lab campaign/Doll pairs** and two older record types,
without changing the original files. The preceding five first-slot
fixtures still yield the exact same upgraded bytes. Newly added
checks cover an older renamed Hexadragon, both old class-2
Harpy/Mermaid checkpoints, and two even older settled quest exports
(mGBA and SkyEmu) retested on the current lab.

```sh
python upgrade_old_doll.py old.sav                  # Check only
python upgrade_old_doll.py old.sav upgraded.sav    # New path only
```

No emulator or third-party Python packages are needed for the copy
step. Stop the game first and keep a backup. This utility expects
an unwrapped 128 KiB cartridge battery produced by a supported
experimental build. It does not update the public patch and is
not a general converter for save states, compressed mobile saves,
unknown checkpoints, or other game releases.

## What changes

- **Old first-slot Reborn (DQR1):** confirms both the entire native
  save bank and exact older Doll record. Updates only the key tag
  and journal checksum in the copy. Harpy/Mermaid sharing 0x8002
  is not evidence; both halves of the historical pair must agree.
- **Legacy settled Auto-Quest (DQS1):** matches the independently
  verified native bank, native return stamps in all four copies,
  exact record, correct checksum and unique related row. Adds a
  timestamp-bound record into one wholly erased slot without touching
  the original row, other records, or lower bank. Unrelated upper
  changes need not block an exact pair, and are preserved.
- Unrecognized, damaged, partial, retired, ambiguous, already
  migrated, or full settled journals are refused. A real delayed
  retry with the same old key prefix must still refuse. Existing
  destinations, including the original battery, cannot be overwritten.

## Emulator checks

Harpy, Mermaid and both settled copies loaded their exact Doll in
desktop mGBA and SkyEmu, with native progress and the newly upgraded
battery unchanged merely by opening Auto-Quest. The older settled
campaigns retained 2,918 and 2,921 XP respectively. The renamed
Hexadragon made it through the longer native opening and departed
in mGBA; the untagged control did not depart. These validate the known
pairs, not every user save. For a different battery, the originating
patch and evidence of the original Doll/return are still needed.

![Old class-2 copies blocked by the game and upgraded copies recognized](../../preview/older-doll-recovery.png)

## Reproduce

Use the original named fixtures: `retired-reclaim-renamed.sav`,
the two [legacy settled captures](../legacy-doll-migration/README.md),
and the historical [Harpy/Mermaid](../class-two-doll-ownership/README.md)
hatch controls recorded before the split. Copy them as
`inputs/{renamed,harpy,mermaid,settled-mgba,settled-sky}.sav`, and
upgrade into `upgraded/`. For each except renamed run the existing
`roster_cold.sh` and SkyEmu probe with `replay_skeleton_sky.py`
against original and upgraded copies, naming the output directories
`<fixture>-<inputs|upgraded>-<mgba|sky>`. Use epoch 1797024500 for
the settled pair; other cases use 1797111200. For renamed, use
`replay_native_first.py`, yielding `renamed-inputs-full` and
`renamed-upgraded-full`. `verify_upgrade.py /path/to/sky-bound-delayed.sav`
checks native outputs and unsafe controls. Do not publish save dumps
or emulator states.
