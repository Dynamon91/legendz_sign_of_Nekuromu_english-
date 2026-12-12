# Golem Forest and Galeria recovery checkpoint

**4/10 project milestones verified.** No release patch, ROM, saved game or emulator state is part of this checkpoint.

## Campaign

- Cold-continued at Raji’s manor, left Delmaiden and entered Golem’s Forest using normal controller input. A separate adapter-free branch reached the Golem, heard the stolen shaved-ice kit dialogue, and started the native level-20 encounter. The Golem was not defeated; Raji’s kit is still outstanding.
- The upper-right trail at the stone arch remains open without defeating Golem. Followed it to Galeria, saved normally, then cold-continued from the actual 64 KiB output with Ally at level 10 and 100 coins. Native output SHA-256 `b900439a6cbad2bd6c883b8014216296cec796c429e009b20a159efd2f7d7c71`.
- This campaign battery verifies route and ordinary Save/Continue, not Android or 128 KiB Soul Doll persistence. See the [previous RetroArch findings](../delmaiden-retroarch-recovery/RETROARCH-QA.md) for the actual desktop compatibility matrix. The new route-only ROM is not a custom-core-whitelisted build.

## Readability

- Removed only the duplicate Japanese subtitles from the Golem’s Forest and Galeria field banners; old English artwork is unchanged. The Command menu now matches **Galeria**.
- Removed the duplicate Japanese subheading under **Forest** in battle, without modifying terrain, battle logic, palettes, timers or other banner data. The matched native Troll display changed only a rectangle below the English title, (1,24)–(40,45), with exclusive right/bottom. Some creature-intro letter spacing remains for a later pass.
- [Native screenshot comparison](../../preview/golem-galeria-recovery.png).

## Reproduce

1. On the exact Delmaiden route ROM SHA-256 `05906dcc1d421564d572f096c822f2d8957c51cf5b3166ac98abb1cb799cfba7`, run `python localize_golem_recovery.py DEL.gba FIELD.gba`; SHA-256 `0076a4fb0daf7bd96c01e22cf29b3c2f21bb0843557e02a666467d1b4e65ac23`.
2. Run `python localize_forest_battle_banner.py FIELD.gba ROUTE.gba`; SHA-256 `963ff37b7a8a17947c0644a6494f967a49198e3aca97e5ada607feed85689ec6`.
3. Replay `raji-to-galeria.txt` on ROUTE with `raji-manor-native.sav` (SHA-256 `4ee434bb4528fe402837d044609e505da4dc9e2b8ecb3c8dc4e8b4cd94b8e773`) substituted for the placeholder, fixed epoch 1797111200 and TZ=UTC in the [mGBA harness](../agadia-rescue-checkpoint/interactive.py). Cold-open its native output with `galeria-cold.txt`. The separately tested Golem optional branch is `raji-to-golem-battle.txt` on DEL. Enemy timing can change across builds; the proven main route uses ROUTE and does not rely on a forced event or state rewind.

**Next milestone step:** Cross Undersea Path, verify the Cure crystal, and return to Raji’s optional kit quest separately.
