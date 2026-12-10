# Coastal banner cleanup and native save checkpoint

The integrated development build now leaves the existing English text on four headings and removes the duplicate Japanese below them: Prairies, Cave, Seventh Shrine, and Seaside Path. The two battle subtitles use Japanese-only tiles; the two field subtitles use the arrival-only label table. Enemy art, meters, palettes, English headers, and level geometry are unchanged.

`build_banner_cleanup.py` accepts the pinned intermediate ROM (SHA-256 `6278a146890506b15fe3f1893d4a8ebd1568941cfe59fb1a8bdb69cf6dbb7ff6`). It validates the original tile regions, table, and label terminators before changing anything. It does not update the public patch. No cartridge ROM, battery, or emulator state is included.

## Replays

Use mGBA 0.10.5's libretro core with the [existing telemetry harness](../first-auto-quest-from-reborn/telemetry.py) and fixed-clock test shim. The positional arguments to `replay_coastal_checks.py` are telemetry script, ROM, a copy of the genuine Middlesouth campaign battery, fixed-clock shared library, output directory, and route (`shrine`, `prairies`, `seaside`, or `reopen`). The first three routes use the same test campaign, with deterministic clock settings. The `seaside` route passes the banner, beats a native Wisp encounter, and uses the game's own Save menu. `reopen` is a new process and uses the newly written battery.

For this checkpoint only the core reported a 64 KiB native write. The matching test battery had a separately confirmed upper 64 KiB virtual Soul Doll record bank that was not accessed by the field replay. The test reconstructed the fixture from the emulator's 64 KiB output and the exact unchanged upper 64 KiB of the input. This is not a recipe to import or upgrade unknown saves.

Three matched frame comparisons restricted changed pixels to the expected subtitle areas: Prairies `(0,24,41,45)`, Seventh Shrine `(158,146,233,160)`, Seaside Path `(122,146,213,160)`. The Cave battle was also checked in 24 matched samples with changed pixels only inside `(0,24,43,45)`. These rectangles use half-open image coordinates.
The arrival overlays run for a different number of frames once the second line is no longer drawn, so continuous input replays across the baseline and cleaned field banner are not byte-identical save comparisons. Both still complete the fight and native save. The cleaned build was cold-reopened at Seaside Path with Ally and 100 coins. It has not yet reached Marinova Harbor.

To run the three static pixel comparisons, put matching frame outputs in `shrine/shrine.png`, `prairies/prairies.png`, and `seaside/seaside.png` under two different run roots, then run `python verify_coastal_banners.py control-root cleanup-root`.

**Next:** continue from the Seaside Path battery to Leila and the Marinova ferry, then verify the harbor arrival and the original story gate.
