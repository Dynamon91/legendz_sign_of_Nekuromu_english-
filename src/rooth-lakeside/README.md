# Rooth Area and Lakeside House checkpoint

This development checkpoint crosses Celeqiurs Woods from the native post-temple battery and enters Rooth Area and Lakeside House in mGBA without the adapter. It checks Triton's dialogue and ordinary Save/Continue. Dermaiden is not yet reached.

- Base development ROM SHA-256: `c9143f84429060d94396629ab10eddb249de974cd40ee3077a82bd983b03da88`.
- Build: `python localize_rooth.py BASE.gba QA.gba`. QA ROM SHA-256: `7c63e8c8974ddb9332bd625da2e0771377bf4956d2381539d57b8ff58fc8f21e`.
- Only the two Japanese-subtitle pointers are changed. Existing English banners, dialogue, field names, encounters and story scripting are left intact.
- [mGBA screenshot sheet](../../preview/rooth-lakeside-checkpoint.png). Native pixel diffs are confined to the subtitle strip: Rooth `(159,146,236,160)`, Lakeside `(147,146,223,160)` (exclusive right/bottom). The matched forest, Triton and cold Continue captures are pixel-identical.
- With `TZ=UTC`, `QUEST_TEST_EPOCH=1797131000` and the existing fixed-RTC preload, run [woods-to-lakeside.replay](woods-to-lakeside.replay) via [the mGBA harness](../agadia-rescue-checkpoint/interactive.py) on both builds. Replace the first path placeholder with your own Woods native battery, SHA-256 `6972b83728118cf05e3f3064aed07e0d56092776c6c58c75d55839c8cd5377a5`. The replay includes normal escapes from random battles, dialogue and an in-game save confirmation.
- The harness exported a 64 KiB battery. For this test fixture, the original upper 64 KiB from that exact Woods input was copied unchanged onto each corresponding output before [cold Continue](cold-continue.replay); this does not verify front-end retention of the upper bank. No battery, ROM or state is in this repo.
- Cold boots both reopened in Lakeside House at (192,144), Ally level 23 and 100 coins. The saves were **not** byte-identical (12 differing bytes); equivalent cold location and visible status, not complete save equivalence, are verified.
- Watch list: some enemy entrances still have wide letter spacing and a tight join before “appears!” (seen on Sylph, Lizard and Serpent). This checkpoint does not change those banners.

**Next milestone step:** Find the overworld route from Rooth Area to Dermaiden and verify the chief's handoff.
