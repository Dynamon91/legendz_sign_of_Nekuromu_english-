# Twin Peaks: Harpy and Shiron

From the verified upper-ridge battery, reached Harpy without the Soul Doll Adapter. Harpy summoned Shiron (level 24). The default Claw loadout lost, returned to the Mydous office, and accepted native Save. Cold Continue reopened there. The untouched and localized test exports match byte for byte for this defeat/retry route.

Equipping V Drive through Talisdam → Skills → Reorder and refilling its Fire Element Power with Fire Crystals cleared Shiron on the chart-only build. Harpy immediately entered as level 26. The whole encounter and victory rewards are still open: no clear flag, experience award, item reward or post-victory return is claimed.

## Display updates

- Translated all six labels on the native battle element chart. Matched captures differ only within the chart, in (3,78)–(123,148).
- Matched V Drive's Japanese battle announcement to its existing English skill-menu label. Uses padding to retain the native glyph count. The on-screen caption was verified in the final build. Changing the caption can change the timing of the fixed controller tape, so the first-phase clear was reproduced on the chart-only build, not claimed for the final build.
- The separate unusable-move battle message still has Japanese text; it was not changed here.

Both builders change presentation only. No stat, damage, experience, drop, access or plot data is altered.

## Reproduce

1. Start with the [Twin Peaks development build](../riverside-twin-peaks/README.md), SHA-256 `08eb9a17143969b312d585e79984d3787ea4ca8ed0ed0a15ae073b34f120d42e`.
2. Run `localize_element_chart.py` using Pillow and DejaVu Sans Condensed Bold. The result is `e3c7c192f017aa3351c75e65a3d7540434b43bd05f62553e05e05b3b207bbb05`.
3. Run `localize_v_drive.py` on that build. The result is `31f9479cc032e024c9bdf7577e42001dbb96487c7f6fa7f834864758915747a3`.
4. Use the [mGBA runner](../agadia-rescue-checkpoint/interactive.py) with fixed RTC epoch `1797131000` UTC. Substitute the native upper-ridge fixture for `@BATTERY@` in the battle tapes, and the post-defeat fixture in the cold-retry tape.

The test harness exports 64 KiB. Cold Continue tests reattach the unchanged upper bank of the input fixture, so they do not prove phone or front-end retention of the upper bank. No ROMs, batteries or emulator state snapshots are in the repository.

[Native screens](../../preview/shiron-harpy-battle.png)

**Next milestone step:** Verify a native resupply or a sustainable skill loadout, finish Harpy, then check the reward and post-victory story handoff. No new public patch.
