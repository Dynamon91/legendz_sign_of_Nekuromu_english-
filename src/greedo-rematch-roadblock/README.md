# Greedo rematch: supplies and a missing encounter after defeat

> **Correction:** This was the outer sigil room. The original retry still works after taking the passage to Muspel’s room. See [the verified rematch route](../greedo-retry-route/README.md).

The level-9 recovery route brought **Mystic Vial** and **Power Stone** back to Ancient City without the Soul Doll Adapter. Power Stone comes from the chest on the three-rope cavern route. Its field pickup now matches the English inventory label. The original English **Mountain** battle banner is unchanged; only the small duplicate Japanese subtitle was removed.

## Rematch roadblock

- Positive control: the native save from before the Greedo loss opens with Muspel on the red sigil. The original dialogue starts the Greedo fight without the adapter.
- After the earlier Greedo loss, the game returned Ally to Kalahari East normally. The supply detour and return were playable and both consumables remained in the bag.
- Returning to the same Ancient City room after that loss showed an empty sigil. A native save and a full mGBA restart reproduced it. Walking up to the sigil and pressing A did not restart the encounter.
- This is a verified failure to re-trigger the rematch on the recovered route, **not** a confirmed diagnosis of a story flag or a fix. Neither boss victory nor the Nezad handoff was verified here. Don't overwrite a working pre-Greedo save with the failed test save.

![Native mGBA screenshots](../../preview/greedo-rematch-roadblock.png)

## Reproduction

1. Rebuild the [level-9 development ROM](../ancient-city-rematch-prep/README.md), SHA-256 `9783624a57e2a912c1e0f80c6c7dc9bd9622897101a66b5c54077838aaf75459`. Apply `localize_power_stone.py` (SHA-256 `49ae20a4c6362a797caa0b98523867e03452396504f503d712034dbd23aa762c`), then `clean_mountain_banner.py` (SHA-256 `37eae559ee0aad66e086ca8999d19fdb6155e8ea6f62a81d0d8c2638f1a286a2`).
2. Run `return-from-mine.txt` on the **unmodified level-9 development ROM** from the native cavern save (`@CAVERN_BATTERY@`, SHA-256 `06f8f728c8d1d1051e1f66a776050fc60653c3d363892b9bfba7d6aad72d378e`). Use the [mGBA runner](../agadia-rescue-checkpoint/interactive.py) at UTC epoch 1797111200. Its `postloss.sav` export hashes to `5f42c525798414fc127690a2f6f014872966989df774487bc9561decf10f992a`. Run `postloss-cold.txt` against that export in a new process on the final ROM; the no-action check and inventory are shown. The supplied route is normal controller input only.
3. For live localization proof, replay the prefix through `shot c25.png` on both text-modified ROMs. The Mountain subtitle-only comparison at `c05.png` differs only at native coordinates `(1,25)–(23,45)` (right and bottom exclusive). The Power Stone caption and inventory are visible separately. Don't assume the original and English pickup text take the same number of frames; the full route was recorded on the original-label build.
4. The positive comparison is [Muspel's opening tape](../muspel-gate-recovery/README.md) with its earlier native pre-loss battery, run on the final ROM. It still shows and triggers Muspel.

No ROMs, emulator states, or battery files are included. The public patch has not changed.

**Next step:** Trace what removes Muspel after defeat, restore a retry without changing story progression, then verify both bosses and the Nezad handoff.
