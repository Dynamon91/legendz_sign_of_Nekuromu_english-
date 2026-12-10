# Ancient City Wisp and Gray Cave checkpoint

![Wisp victory, the Wind Pendant clue, and Gray Cave](../../preview/wisp-gray-cave-checkpoint.png)

- From Ancient City, a native Surf Tor return awarded 225 XP and raised Ally from level 10 to level 12. On a continuous replay from that trained battery, Ally fled the random encounter, beat the scripted Wisp with Claw, and earned a Fire Crystal. Wisp explained that the Wind Pendant can put out Muspel’s flames and pointed northwest.
- Saved at the city stairs. A separate cold Continue reopened that scene and showed two Fire Crystals (one previously held, one from Wisp) and one Magic Stone.
- From the post-Wisp battery, a second continuous controller route left Ancient City, followed the east cliff, crossed the stream near the eastern bend, and reached the gray entrance by the oasis. A native save and a separate restart opened Gray Cave with both rewards retained.
- Removed the duplicate Japanese subtitle from the Gray Cave banner while keeping its existing English label, graphics, and timing. Paired entrance tests from the same outdoor approach differed only in the subtitle area; the two 64 KiB campaign saves matched byte for byte. The independent full replay uses different encounter timing and is not asserted byte-identical to the shorter paired test.
- All tests were run in desktop mGBA without an adapter. No story flags, stats, or inventory were injected. The Wind Pendant and the Nezad food handoff are still unverified. No new public patch was released.

## Reproduce

Build from the [Ancient City development ROM](../ancient-city-arrival/README.md), SHA-256 `b48dd3f006d205f47d1f60e8410625a82bf0269773d5ab649c61ccf52607f79e`. Run `python localize_gray_cave_banner.py BEFORE.gba AFTER.gba`, giving `0147b60fb38eb87e492f45f46d1f821e5adcbaed77a4ef29fff3c011e0c88a35`.

1. Use [the previous Surf Tor tapes](../wyvern-victory-checkpoint/README.md), `surf-repeat.txt` at fixed epoch 1797114780 UTC with the native level-10 Ancient City battery, and `surf-return.txt` from its departure battery at 1797115680 UTC. This yields the level-12 battery `79443e382be0d9d9cd329d6b03133cac1fdde3340ba3ac88310b9d8ea8a37d02`.
2. Run `wisp-victory.txt` with that trained battery on BEFORE using the [controller runner](../agadia-rescue-checkpoint/interactive.py) at epoch 1797115740 UTC. Use the ensuing native post-Wisp battery for `wisp-cold.txt` and `city-to-gray-cave.txt` (the latter on AFTER), at the same fixed epoch. Substitute an absolute native battery path for `@BATTERY@` in each tape. Expected full Gray Cave campaign output SHA-256: `6abd0308fe210f14390e1453765bd68022a958810b694cac19e223799148f054`.
3. `compare-gray-banner.txt` uses a normally reached outdoor approach snapshot before pressing Up for the entrance. The before/after campaign exports both hash to `33aebbcc1a6a88530902a1332c96c6a3798c23564d42908f218ed7e61819d4aa`. It is independent of the full traversal and must not be used as evidence of that route.
4. For these specific field fixtures only, append the unchanged upper bank of the exact native input battery to the 64 KiB campaign output before cold Continue. Run `gray-cold.txt` on AFTER in a fresh process. This upper-bank procedure is not a general save repair. No ROMs, batteries or snapshots are in the repository.
