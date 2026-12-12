# Delmaiden, two English rental conversations, and RetroArch save safety

**4/10 project milestones verified.** Development evidence only. The public BPS is unchanged. No ROM, battery, saved state or compiled core is published.

## Native campaign and localization

- Followed normal controller input from Lakeside House through Rooth Area and Delmaiden Town, then entered Raji’s manor. Exhausted his first conversation, including his request to bring back the shaved-ice kit. The native Save reopened in the manor on desktop mGBA 0.10.5. Golem Forest has not yet been reached on this recovery path.
- The guarded Delmaiden builder retains the English arrival art, suppresses the second Japanese line, corrects the Command menu spelling to **Delmaiden**, and restores Raji’s speaker name. Output SHA-256 `05906dcc1d421564d572f096c822f2d8957c51cf5b3166ac98abb1cb799cfba7`. The two route saves had equivalent visible progress but were not byte-identical.
- Localized four dialogue body pages for Carbuncle and Wisp. Both rentals were played from the Nezad battery; the two-line bodies fit at 240×160, the correct slot showed Rented, and both free tickets left the wallet at 100 coins. Speaker nameplates and other rental profiles still need translation. Output SHA-256 `e9ee36f657876cc378f5629e884f3b19f8bddbe4a51554427d296b4ba382dd07`.
- Use the public controller tapes with the [mGBA replay harness](../agadia-rescue-checkpoint/interactive.py), fixed RTC epoch 1797111200, TZ=UTC, and copies of the corresponding native batteries. Lakeside input SHA-256 `ed318826165b1018b37388d51d3c3b41ad95ed9e9d9532ba5d2341258adcd5cf`. Raji output SHA-256 `4ee434bb4528fe402837d044609e505da4dc9e2b8ecb3c8dc4e8b4cd94b8e773`.

## RetroArch blocker

- Stock Linux desktop RetroArch 1.21.0 plus mGBA 0.10.5 imported only the lower 64 KiB of a real 128 KiB save. It then wrote a 128 KiB file whose upper bank had been erased. Do not rely on file size, and do not test with your only copy.
- The exact-build core override preserved the entire battery unchanged and left the retail game untouched. The full five-case disk matrix also passed on the new integrated build. Android and other mobile frontends were not tested. Standalone desktop mGBA remains the verified way to load the save without a custom RetroArch core.
- [Detailed RetroArch test, pinned builds, and source](RETROARCH-QA.md). [Real game captures](../../preview/delmaiden-retroarch-recovery.png).

Integrated ROM SHA-256 `3a0115a026dce1b1243e3ff756709df1d137e705d6b39bb494541f00195d8327` / CRC32 `95755F7B`. Build via `integrate_delmaiden.py` from the exact game inputs, including the [previous integrated build](../rooth-soul-doll-recovery/README.md).

**Next milestone step:** Enter Golem Forest and verify its guard encounter, translate the remaining rental nameplates, and test a native 128 KiB battery on Android.
