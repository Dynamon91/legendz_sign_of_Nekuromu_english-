# Greedo rematch: correct route and HP recovery

This supersedes the [earlier missing-rematch report](../greedo-rematch-roadblock/README.md). **There are two rooms with nearly identical red sigils.** The empty room on the post-loss save is the outer room, not proof that Muspel was removed. From there, reach the passage on the northwestern side (by the third pair of pillars), then head north into the next room. Muspel was present on that same post-defeat save. No story flags or encounter code were changed.

- Saved in the correct room with Mystic Vial and Power Stone. A fresh mGBA process reopened with Muspel in place, and the original dialogue started level-14 Greedo without a Soul Doll Adapter.
- Used Mystic Vial in that normal battle. The game displayed **340** in cyan, filled Ally's HP bar, and removed the vial from the battle bag. The Japanese HP recovery suffix now reads **HP up!** with the same three-glyph layout, placement and timing. It does not change item effects or amounts.
- The paired item-use replays exported byte-identical native batteries. This is an in-battle comparison, not a save after a boss win. Greedo and Muspel victories and the Nezad handoff are still open.

![Native mGBA screenshots](../../preview/greedo-retry-route.png)

## Reproduction

1. Rebuild the [return-route development ROM](../greedo-rematch-roadblock/README.md), SHA-256 `37eae559ee0aad66e086ca8999d19fdb6155e8ea6f62a81d0d8c2638f1a286a2`. Apply `localize_hp_recovery.py` for the text-only variant, SHA-256 `bd48c415b81937141deb3cd41aab9a3bddb052610c3d86add8dc5a18756f6e77`. Pillow and DejaVu Sans Bold Oblique are required for the glyph artwork.
2. Run `route-to-rematch.txt` on the return-route ROM with the [mGBA runner](../agadia-rescue-checkpoint/interactive.py) at UTC epoch 1797111200. Use the actual post-loss battery for `@POSTLOSS_BATTERY@`, SHA-256 `5f42c525798414fc127690a2f6f014872966989df774487bc9561decf10f992a`. It saves in Muspel's room with SHA-256 `c9f6dd88188cc6bdfa86ad8d1053231704fdb1434feee4978e1ee698590434d2`.
3. Run `greedo-heal.txt` in a fresh process for each variant, starting with that native Muspel-room save. Captures match apart from the two ticker frames; at the fully visible sample the change is confined to the suffix rectangle `(187,146)–(229,160)` (right and bottom exclusive). The cyan amount matches and the battery export remains byte-for-byte unchanged in both tests. No save states are used in the replays.

No ROMs, batteries, or emulator states are included. The public patch has not changed.

**Next step:** Defeat Greedo and Muspel from the recovered room, then verify the reward and the Nezad handoff.
