# Marinova ferry: native campaign checkpoint

Continued from the Seaside Path campaign battery in desktop mGBA 0.10.5, with no adapter, campaign edits, forced warps, or injected scene playback. The cold input replay navigates three sections of the cave, clears a native Wisp encounter, takes the coastal path to Midden Village, meets Feel and Leila, receives the map, and reaches the ferry. Both branches of the native choice were tested: No leaves the campaign at the dock and Leila says she will wait; Yes plays the crossing and arrives at Marinova Harbor. The party retains Ally and 100 coins. Used the game's Save menu, then cold-continued from the resulting battery at the harbor.

The existing English arrival headers are unchanged. `localize_marina_arrivals.py` removes duplicate Japanese subtitles from Midden Village and Marinova Town by changing only two table pointers. It accepts the integrated coastal banner and loot build (SHA-256 `8817a58ada9acc2fb0545b29cf899392da7d062aba5524ee37fb360e5f1810a4`). This stage outputs SHA-256 `5a385e823bb1d874a75781ec67cf3712c8df291af7b4b03b9fa49f358bd65b78`. It does not change dialogue, collision, story flags, or the public preview patch.

## Reproduce the checks

Use the [existing telemetry harness](../first-auto-quest-from-reborn/telemetry.py), mGBA libretro core, fixed-RTC shim, and a copy of the exact native Seaside Path checkpoint. The private ROM, battery, and states are not committed. From the emulator harness directory, run `python replay_marinova.py TELEMETRY ROM SEASIDE_BATTERY RTC_SHIM OUTPUT`. Repeat with the banner edit applied and an independent output directory. Add `--no` to test declining the ferry. The route runs from cold boot with controller inputs only.

Run `python verify_ferry_replays.py BASE_RUN EDITED_RUN`. For the two arrival frames, changed pixels are restricted to the Japanese subtitle areas: village `(96,145,223,160)` and Marinova `(138,146,221,160)`. The paired runs produced the same 64 KiB native save, SHA-256 `06f5d470ce8ff60eca697af849b0056ea9d889607711c25cf340dc806d56e667`. Sampled English cutscene and choice frames match exactly. For cold Continue on this verified lab fixture, the untouched upper 64 KiB was copied from the exact previous battery. This is not a general save migration procedure.

[Preview from the edited run](../../preview/marinova-ferry-checkpoint.png). The [archived player route discussion](https://kako.5ch.io/test/read.cgi/handygame/1105456518) and [walkthrough](https://bbs.newwise.com/thread-124437-1-1.html) supplied route context; the actual evidence here is the game replay.

**Next milestone step:** Walk from Marinova Harbor through the town square to the temple. Check the high priestess's dialogue and the route into the next area. Full campaign, phone emulators, and physical hardware remain unverified.
