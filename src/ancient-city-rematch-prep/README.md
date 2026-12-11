# Ancient City rematch preparation: recovery, Warp Stone and Ifrit

Starting from the native Greedo approach, the controller route deliberately loses, recovers at Kalahari East, wins a Salamand encounter and returns to Ancient City without the adapter. The Flame Card is a normal Salamand drop, **not** a Greedo or Muspel story reward. The southern chest awards one Warp Stone. Its caption now matches the English inventory label. A cold Continue retained both items. On a disposable copy, using the stone returned the party to Kalahari East and removed it from Items.

Continued the training branch with the original-label chest battery. Flood defeated level-10 Ifrit and raised Ally to level 9 without the adapter. The normal reward is one **Aroma Vial**, which restores MP, not HP. Its battle Found ticker now matches Items. After a full restart the training battery retained level 9, the Flame Card and the Aroma Vial. The two boss victories are still open.

## Artwork and save checks

- The guarded Warp Stone hook changes only the display name for item 51 in the field pickup script family. The capture differs only inside the pickup line (native 240×160). Paired replays had the same visible results and reopened with the same inventory, but differed in 12 native save bytes; do not treat them as byte-identical.
- The guarded Aroma Vial hook changes only the native battle Found lookup for item 10. Other callers and metadata remain unchanged. The ticker capture differs only within the bottom 15-pixel strip. Both training exports matched byte-for-byte when both variants used the same original-label chest battery.

![Native mGBA captures, shown at 2×](../../preview/ancient-city-rematch-prep.png)

## Reproduction

1. Build on the [Magic Stone development build](../greedo-magic-stone-recovery/README.md) (SHA-256 `0ab529fb7ae537193470e55431c61622ac74f7599ffa957e8318bb31af4d3b96`). Run `python localize_warp_stone.py MAGIC.gba WARP.gba` (SHA-256 `0dfd4cc421f59d5828346f8c3ec6696d0f22638954337d5c4475b12b50a47904`). Run `python localize_aroma_vial.py WARP.gba FINAL.gba` (SHA-256 `9783624a57e2a912c1e0f80c6c7dc9bd9622897101a66b5c54077838aaf75459`).
2. Use the [mGBA controller runner](../agadia-rescue-checkpoint/interactive.py) and fixed UTC epoch `1797111200`. Run `rematch-supply-route.txt` on MAGIC and WARP against the [native Muspel-room battery](../muspel-gate-recovery/README.md). MAGIC's export is `3a3aa5a7f6cd20efb64d65c8ebfc34af1c54ebfeba559318358daf120bf53ad4`; WARP's is `5b1239f5a10b21c0655017eb60df0d2e82991cc2a49a5e994247f456bf4a7cbc`. `warp-use-cold.txt` uses WARP's export to demonstrate native use.
3. For the matched Ifrit reward, supply **MAGIC's** export to `ifrit-training.txt` on WARP and FINAL. Both runs export SHA-256 `a107ef956c8b3e102406db9578541ad99a1f8a3fc28a065c12f7c3f9e92e59fe`. Use that export with `trained-cold.txt` in a fresh process. The pickup and training tapes use normal inputs and native battery data, not emulator states.

This checkpoint contains no ROMs or save files. The public patch has not changed.

**Next step:** Add HP recovery to the level-9 loadout, then clear Greedo and Muspel and verify the reward and Nezad handoff.
