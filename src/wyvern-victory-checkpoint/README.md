# Wyvern victory and native reward

![Surf Tor training, Wind Lea translations, Wyvern reward and cold Continue](../../preview/wyvern-victory-checkpoint.png)

- From the level-7 arena battery, two native Surf Tor expeditions with the XP tip awarded 225 XP each, even though the monument objective failed without its key item. Ally reached level 10. Emulated clock advances represent the wait between departure and return. No stats, inventory, or flags were edited.
- From the resulting native battery, Ally used a Power Stone in battle and defeated the level-12 Wyvern using Claw. The game awarded one Magic Stone. The Dwarf thanked the player and agreed to return the food to the village. Native Save and a separate cold Continue reopened the cleared arena with Magic Stone still at quantity one.
- Leaving the arena back through the tan cavern was checked separately from a native controller snapshot. The food handoff and next story gate are not yet verified.
- Translated two native Wind Lea diary records. Existing line breaks, scroll timing and glyphs are preserved. In a paired return from the same Wind Lea departure battery, only the diary text region differed and the two 128 KiB claim batteries were byte-identical.
- The Magic Stone ticker selects only the name displayed by the native Found caller. The two full mGBA victory replays differed only in that ticker; the field, inventory, and saved campaign bank matched pixel for pixel or byte for byte, respectively. All gameplay ran without the adapter. No new public patch was released.

## Exact replays

Use the existing [controller runner](../agadia-rescue-checkpoint/interactive.py). Replace `@BATTERY@` with the native input battery's absolute path. Set the fixed clock shim to TZ=UTC. Do not mix the independent Wind Lea localization test with the Surf Tor or battle fixtures.

1. Rebuild the [Shift Element development ROM](../wyvern-wind-shift-training/README.md), SHA-256 `04a9cf22f2917ec51b06dd8cb640f52ceab3e2c97f1c5ccc01f047088ecd46de`. Apply `localize_wind_lea_victory.py BEFORE.gba DIARY.gba --font /usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf`. The output is `2678816c16cde9afb393b94866124e0e49b6aeaab34030738d35985fd843ca64`. Then run `python localize_wyvern_reward.py DIARY.gba FINAL.gba`: target `3e569240229f3c8b1ba722179398c7e5b72e0a44d6d23b284d182dc7a9ff08df`.
2. Run `wind-victory-replay.txt` against same Wind Lea departure battery on BEFORE and DIARY at epoch 1797111800. Use the matched proof frames 20, 21, 23, 24 and 25 and compare `claimed.sav`.
3. With the level-7 arena battery and BEFORE, run `surf-departure.txt` at 1797111860, then `surf-return.txt` from its departure battery at 1797112760. This reaches level 8. On DIARY use `surf-repeat.txt` at 1797113760 from that level-8 return, then `surf-return.txt` at 1797114660. The repeated route starts with Surf Tor already selected on the map. This produces the level-10 test battery.
4. From the resulting level-10 arena battery, run `wyvern-win.txt` on DIARY and FINAL at 1797113780. Both native campaign outputs have SHA-256 `fa55ac6c5a51225a36f44df994e610737702e9a62c6e2d1cd06caf0353a0b229`. For this private field fixture only, append the unchanged upper bank from that specific level-10 input battery before running `wyvern-cold.txt` in a fresh process. This upper-bank procedure is not a general save repair.

No Nintendo ROM, battery or emulator state is included.
