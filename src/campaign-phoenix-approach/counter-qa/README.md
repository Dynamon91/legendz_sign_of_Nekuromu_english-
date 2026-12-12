# Fire Trial preparation: native battle XP and retaliation caption

**4/10 project milestones verified.** Campaign QA is still in progress. This is not a full patch or proof that the campaign has reached the credits.

- From the stocked Delmaiden checkpoint, travel to Rooth Region. Ally at level 10 beat level-13 Cait Sith with Flood and three normally consumed Dew Vials. The native victory displayed **30 XP!**. The resulting 64 KiB battery cold-continued at (283,176), without a physical adapter, and was not changed by Continue.
- The latest campaign build still referenced the Japanese retaliation ticker. The guarded builder ports the existing English **Counter!** caption from the earlier Volcano checkpoint. Exactly four pointer bytes change at `0xfc9564`. No battle stats, damage, scripts, story gates, or save mechanics change.
- The original and caption-only builds replayed the same battle, hit the same prompts, and exported byte-identical native batteries. Sampled video frames also matched throughout. **This fight did not exercise the retaliation ticker**. Its native trigger had previously been tested on the separate Volcano branch; live triggering on this candidate remains open.
- The currently verified milestone count remains 4/10. The next campaign objective is to build enough strength for Phoenix, complete the Fire Trial, and take the ferry.

## Reproduce

Patch the exact campaign build with `python localize_retaliation.py BASE.gba OUT.gba`. Input SHA-256 `50418d46d09ee01f02c29322834c8fc6dbde274aaf69222c7bd95db159d9d83d`; output `38c01bdb50ab73d2a76bf2e09e52fd316663e342ac07c1d6d1733b58e9cda6c6`. Run the controller-only mGBA 0.10.5 tapes at TZ=UTC and the pinned fixture epoch 1797111200. Use your verified copy of the stocked town battery (`e0a212b2ba89178c7342eeb434ca03ce931b6d3189ebc6d84e6fb58e9ae4737c`) for `@STOCKED_TOWN@`. Replace `@CAIT_SAVE@` with the resulting native battery (`0020dbb52cdc50aa8f0e943f38bc3703d5c96ea37b3958fb809843ee2db40c4d`). No cartridge ROM, battery or savestate is distributed.

[Native 240×160 captures](../../../preview/campaign-cait-native-qa.png)

**Next milestone step:** Verify an efficient, adapter-free way to level the campaign party, then defeat Phoenix through native battle and continue the story.
