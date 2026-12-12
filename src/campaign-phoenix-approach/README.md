# Campaign QA: Volcano's Fire Trial

**4/10 whole-project milestones verified.** This is a campaign development checkpoint, not a finished trial or release.

- Found the upper lava route using the ordinary ladders and exits. Saved at the northeast ledge, fully restarted mGBA, and continued from the native save without the adapter.
- Reached Volcano and started the level-20 Phoenix battle. The level-10 Ally entered with low HP and lost normally; the game returned to Delmaiden rather than crashing or requiring the accessory.
- Used the inn's normal free rest. Cold Continue opened with full HP and MP and 100 coins. There were no save edits.
- Cross-checked the 332-page existing English finale block against the published Storm Castle preview; it is present in the current development ROM. This is a byte comparison, not live verification of the ending.

[Native screenshots](../../preview/campaign-phoenix-approach.png)

## Reproduction

Use the [existing Clear Mind build](../fire-den-clear-mind/README.md) (SHA-256 `50418d46d09ee01f02c29322834c8fc6dbde274aaf69222c7bd95db159d9d83d`) in the pinned mGBA 0.10.5 runner with UTC RTC epoch 1797111200. Replace the battery placeholder with a private copy of the corresponding native save. The approach, trial, and inn tapes start at the prior Crit Stone checkpoint, not at the lower-shelf vial checkpoint. The campaign saves are 64 KiB; the runs do not test 128 KiB virtual Doll compatibility. No ROMs, batteries or savestates are included.

**Next milestone step:** Win the Fire Trial with the healed party, take the emblem to Delmaiden and continue the main route through the ending. The public patch is unchanged.
