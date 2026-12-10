# Dwarf's Mine route checkpoint

From the open Element Orb chest, follow the ledge to the southeast and take the short northeast/right approach through the rock wall. That is the tunnel forward, not the doorway back to Kalahari West. In the next cavern, descend the dark ramp, loop northeast around the rocks, and follow the lower ledge through to **Kalahari East**. The southwestern trail there leads into the **Dwarf's Mine**.

The native route uses only controller inputs in desktop mGBA 0.10.5, without the adapter. The entrance replay on the final development ROM crosses Desert Path, reaches the mine, saves through the menu, and cold-continues at the mine entrance. Separately, the full replay on the previous development ROM follows the ropes to the outdoor skill crystal, learns **Blow**, uses a Spirit Dew, and saves. That deeper native battery also cold-continues by the crystal on the final ROM. The mine boss itself is not verified.

## Localization and verification

Two duplicate Japanese lower bands were removed from the native **Kalahari East** and **Dwarf's Mine** arrival labels. The existing English lettering and scenery are untouched. The paired captures change only the bottom subtitles, and the same deep battery cold-reopens pixel-identically across the two builds. Random encounters can differ with frame timing; the adjusted final-build tape avoids relying on the older tape's different sequence of encounters. It includes a further successful flee in Kalahari East.

1. Reconstruct the verified [Desert Cavern build](../desert-cavern-checkpoint/README.md).
2. Run `python localize_mine_arrivals.py CAVERN.gba MINE.gba`.
3. With the verified Orb fixture, run `python replay_mine.py ../agadia-rescue-checkpoint/interactive.py MINE.gba ORB_BATTERY RTC_SHIM OUT --entrance`. Use the same desktop mGBA core and fixed clock as previous checkpoints.
4. To reproduce the deeper Blow checkpoint, run the replay on `CAVERN.gba` without `--entrance`. The resulting battery can be cold-tested under the final ROM with `--reopen CHECKPOINT`.
5. Pair the approach states using `--east-state` and `--mine-state` with the native snapshots from the input replay, then use `verify_mine_frames.py` on the matched captures.

- Input ROM SHA-256: `fb23c3d06b4c9d3931df1237966c52612a540af0aad34e476ad1f444601c191d`
- Final ROM SHA-256: `1b31a567c42d9e4cab150e8c5372598c35f6b916fc5a037c1512ccef068a06af`
- Initial Orb fixture SHA-256: `b363d89822d127f8651c61ee1503c7b4c495b4f13e5c0641e4f4c63b569c538c`
- Final mine entrance fixture SHA-256: `a6b5226a38c7b51bd9c2c57d5b072fc83bd9128e2b439b2617f5b46baa58aef2`
- Deeper Blow checkpoint SHA-256: `5c57ad17acdd4f2cb30a423949bffd48de055ec574fdd1e7b9d9abe9c30be841`

[In-game captures](../../preview/dwarf-mine-checkpoint.png). ROMs, batteries and save states are not included. No new public preview or full patch was released.

**Next milestone step:** Find and verify the mine's boss route and story reward.
