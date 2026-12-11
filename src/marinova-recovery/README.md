# Recovered campaign: Seaside Path to Marinova

This checkpoint starts from the recovered native Seaside Path battery,
not a downloaded or edited late-game save. It clears the cave route,
including the side passage that links to its lower platform, then crosses
the coastal route to Midden Village, speaks with Feel and Leila, and
takes the regular ferry. It uses no adapter, state loads, scripted warps
or campaign edits in the published controller replays.

## Build and verification

1. Build the [recovered Seaside Path ROM with the English attack
   notice](../seaside-recovery/README.md).
2. Run `python rebuild_midden_arrivals.py ATTACKS.gba MIDDEN.gba`.
   The ROM SHA-256 must be
   `8f2b69aa854bf1fa1b9150b50b0da767e4462470d396b3de3d793a33cca1e2cb`.
   This restores the existing arrival-banner cleanup for Midden Village
   and Marinova Town on the recovered branch. It changes two pointers
   and leaves the existing English text and artwork in place.
3. Replace `@SEASIDE_BATTERY@` with the matching native save
   (`516e5dddafbe7843695f27fd7557c790e1e4c59985e733b2b32e15f8457d64ba`).
   Feed [board-replay.txt](board-replay.txt) or
   [decline-replay.txt](decline-replay.txt) to the
   [interactive mGBA driver](../agadia-rescue-checkpoint/interactive.py).
   Compiling and setting the [fixed clock](../seaside-recovery/README.md)
   to `1797111200` UTC reproduces the tested timing.
4. Start a fresh emulator process and use
   [harbor-cold.txt](harbor-cold.txt) with the exported Harbor battery.
   ROMs, batteries and emulator states remain private.

## Results

- The cave route included a natural Giant Crab fight; the coastal path
  also included a native Assassin fight. Both replays reached Midden
  Village and Feel and Leila's dialogue normally.
- Choosing No leaves the party at the dock and Leila says she will wait.
  Choosing Yes reaches Marinova Harbor. The Harbor battery cold-continued
  on the dock after a full mGBA restart.
- Both arrival edits stayed within the duplicate subtitle regions:
  Midden `(96,145,223,160)` and Marinova `(138,146,221,160)`. Of the 33
  paired frames, 29 were pixel-identical; two more differed by a few
  motion pixels outside the arrival scenes.
- Both boarding runs produced the same 64 KiB native Harbor save:
  `9ec569f60d9afbbb5e9f8abe899b62177b06e585ef6869617699ca52ed6d0177`.
  This test does not certify virtual Doll data in a separate flash bank.

![Marinova recovery route](../../preview/marinova-recovery-preview.png)

The **full late build, actual depleted-move trigger, and Twin Peaks reward
remain unverified in this recovery pass**. The public patch is unchanged.

**Next milestone step:** Reach the Marinova temple, verify Mia's handoff
and reopen the Rockwall Cave route on the recovered campaign.
