# Wyvern Shift Element and Wind Lea training

![Matched Wind shift frames, quest reward, and cold Continue](../../preview/wyvern-wind-shift-training.png)

- Added English display strings for the seven native Shift Element announcements. Only the text pointers and reserved glyph strings change; battle code, damage, field effects and campaign flags are untouched.
- The native **Wind shift!** branch was verified in the Wyvern fight in desktop mGBA, without an adapter. In the matched controller replays, the only differing pixels were in the announcement at the top. The next battle field and menu matched pixel for pixel. The other six strings are installed, not yet live-tested.
- From the private pre-fight arena battery, restored the original Ally Doll, departed on Wind Lea, and cold-booted after the quest timer elapsed. The native report awarded **55 XP and a Magnifier** and raised Ally from level 6 to level 7. A further cold Continue reopened the arena at level 7 without replaying the reward.
- This is preparation, not a Wyvern victory. Ally's story reward and the next gate remain unverified. Some Wind Lea diary lines are still Japanese. No new public patch was released.

## Reproduce

Build from the [mine-chest development ROM](../dwarf-mine-chest-localization/README.md) with `python localize_element_shift.py before.gba after.gba`. Input SHA-256 `6a2c2c402543ac7c9665b699f5cd0d644c2ac850c14e9770fb99d4f1a5d87666`; output SHA-256 `04a9cf22f2917ec51b06dd8cb640f52ceab3e2c97f1c5ccc01f047088ecd46de`.

Use the [controller runner](../agadia-rescue-checkpoint/interactive.py) and substitute the absolute path for `@BATTERY@` in each tape. The matched `wind-shift-replay.txt` tests start from the native Wyvern checkpoint. Run `quest-departure.txt` at fixed epoch 1797111200, `quest-claim.txt` in a fresh process with its departure battery at 1797111800, then `quest-reopen.txt` with its claimed battery at 1797111860 (TZ=UTC). Only the RTC changes to represent elapsed time. The 128 KiB reward battery was written by the game. Keep training fixtures separate from the untouched pre-fight battery. Do not rely on emulator snapshots by themselves for Doll testing: the native battery must be present in the process. No ROMs, batteries or snapshots are in the repository.
