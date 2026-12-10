# Delmaiden and Raji checkpoint

Verified a continuous, adapter-free route from the Lakeside House battery through Rooth Area, into Delmaiden, and to Raji’s manor in desktop mGBA. No save states are loaded by the proof replay. The crossing passes south around the first river, travels north along the east bank, then loops west and back toward the town entrance around the northern creek.

- Base development ROM SHA-256: `7c63e8c8974ddb9332bd625da2e0771377bf4956d2381539d57b8ff58fc8f21e`.
- Build: `python localize_delmaiden.py BASE.gba QA.gba`. QA ROM SHA-256: `5ae1a9e180d8371a2e89c0dafaaa522d02495cd2b02b5adbaa88614dc5874e5f`.
- The build removes the duplicate Japanese arrival subtitle, retains the native `DELMAIDEN TOWN` banner, matches the pause-menu spelling, and changes Raji’s speaker nameplate from Japanese to English. It does not modify encounters, dialogue logic, map collisions, or quest flags.
- [mGBA screenshot sheet](../../preview/delmaiden-raji-checkpoint.png). The matched Raji screenshots differ only in the nameplate pixels. The banner animation was sampled at a slightly different position; the source English glyph data is untouched.
- With `TZ=UTC`, `QUEST_TEST_EPOCH=1797131000` and the established fixed-RTC preload, run [Lakeside to Raji](lakeside-to-raji.replay) via [the mGBA harness](../agadia-rescue-checkpoint/interactive.py). Use the native Lakeside checkpoint, SHA-256 `9097baafd60fb2080286453078c2c8f04c0c1a1eab899217e83afaad240e15f1`, in place of its placeholder.
- Raji’s whole first conversation completed through his request to retrieve the stolen shaved-ice kit from Golem Forest. The builds produced byte-identical native battery exports afterward. Both cold continues reopened at (256,208) in the manor with Ally at level 23 and 100 coins.
- The harness exported a 64 KiB battery; the input’s original upper 64 KiB was appended unchanged to each binary before [cold Continue](cold-continue.replay). The reconstructed private test battery SHA-256 is `f1eed009c3ce4aefc54e51ed7a9108d62b6699b58abc8ea72a25270f373ee894`. This does not verify front-end retention of the upper bank. No ROM or save data is committed.

**Next milestone step:** Verify the native Golem Forest entrance and guard encounter. Raji’s quest reward and the road to Undersea Way are still open.
