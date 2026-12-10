# Antidote and Silver Stone

Two Japanese battle rewards appeared independently of the already-localized inventory names. Battle-only name slots in the isolated display table (item 14, Antidote; item 60, Silver Stone) now point to compact English labels. The translation does not change item IDs, loot rules, item effect data, inventory labels, or XP. The packed English artwork uses the existing ticker style, with separate 12-pixel advance values for the new characters. Existing mapped glyph descriptors are checked against the pixel data of the originals.

`localize_battle_drops.py` expects the pinned pre-banner integrated ROM (SHA-256 `6278a146890506b15fe3f1893d4a8ebd1568941cfe59fb1a8bdb69cf6dbb7ff6`) and DejaVu Sans Bold Oblique at size 13. It validates the exact output SHA-256 `07a852d02289b1e7ec2cc9c0f7e2f586af327113537bd80d00272dd5a850b20a`. Apply `build_banner_cleanup.patch(..., verify_hash=False)` only to that verified loot build, not to an arbitrary ROM. Combined build SHA-256: `8817a58ada9acc2fb0545b29cf899392da7d062aba5524ee37fb360e5f1810a4`. Public distribution is unchanged.

## Cold battle replay

Run `RTC_SHIM=/absolute/test/shim.so bash replay_drop_fixture.sh ROM MIDDLESOUTH_BATTERY OUTPUT` with `telemetry.py` and the libretro core in the harness directory. The natural Wisp reward is Silver Stone. In a separate, never-distributed display-only control, repoint Wisp's battle name slot at `0x151d4b0` to `0x0951f820` to test Antidote's rendering in the same scene. This control still drops Silver Stone. A native Antidote drop has not yet been replayed with the final label. At frames 3990, 4150, and 5350, compare the ordinary battle frames. At 5940, compare the reward message; the paired replays produced identical 128 KiB batteries (`ac9d0b79dea568b747c2e433959001be3ce5135e451c90f8f197636ca71582be`). The three non-reward samples were pixel-identical. The combined build also saved the exact same Seaside Path battery bytes as the banner-only build.

[Native and display-only screenshot comparison](../../preview/battle-drops-checkpoint.png).

**Next:** find a natural Antidote drop during the campaign replay through Leila and the Marinova ferry.
