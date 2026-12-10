# Nezad Village investigation checkpoint

Started from the native Volcanic Path cavern battery (no adapter). Crossed the wet cavern and the rocky exit, learned **Flood** from the optional blue crystal, and reached **Nezad** by turning southwest from the eastern bank toward the town model on the grass. The existing pre-Nezad story guard still blocks the other cave and the forest. In Nezad, the Elder explains the food theft. The woman near the eastern house triggers the Dwarf encounter scene. The Dwarf flees. A native Save and cold Continue reopen beside the woman with Ally and 100 coins. Fighting the fleeing Dwarf is outside this checkpoint.

## What changed

- **Geyser / Desert:** blanked the duplicate Japanese OBJ tile lists only. The existing English names, opponent and meters are untouched.
- **Nezad Village:** replaced the truncated stock English banner `NEZADO VILL` using the spelling from Mia’s dialogue and removed the duplicate Japanese lower string.
- **Elder:** replaced the Japanese speaker tag with `Elder`. Dialogue body and native event logic are untouched.

[Desktop mGBA captures](../../preview/nezad-village-checkpoint.png).

## Verification

- The full controller replay from the previous battery reproduced the native adventure and Nezad battery on the input build.
- The same fixed-frame input through the whole cavern did not reproduce the later encounters on the new build. Do not treat that single input tape as an uninterrupted pass on the final ROM.
- The matched checkpoint replay from the native room state immediately before talking to the Elder completed the investigation on both builds, hit the fleeing Dwarf scene, and generated **byte-identical native saves**. A separate cold Continue on the final ROM opened Nezad.
- Matched Geyser capture from fresh cavern Continue and Desert capture from the native pre-animation Wyrm battle state changed only their Japanese subtitle pixels. Paired Nezad arrival and Elder captures changed only the banner and speaker-name areas. See `verify_nezad_frames.py`.
- Tests ran in mGBA 0.10.5 desktop. They do not prove mobile compatibility or the remaining campaign.

## Reproduce

1. Reconstruct the Volcanic Path development ROM from the [previous checkpoint](../volcanic-path-checkpoint/README.md).
2. Build with `python localize_nezad_route.py VOLCANIC.gba NEZAD.gba`.
3. Replay the route on the input ROM with `python replay_nezad.py ../agadia-rescue-checkpoint/interactive.py VOLCANIC.gba CAVERN_BATTERY RTC_SHIM OUT`. The same command with `--elder-state STATE` accepts the genuine room snapshot captured immediately before talking to the Elder. Use the same mGBA core and fixed clock as the previous checkpoint.
4. The screenshot verifier accepts the matching 240×160 PNG names listed in the script. It does not substitute for checking a native route or save.

- Input ROM: `0b9da63d49b1988d63907354cc0267f93a72e099b04aba078262cb5c6c3858fe`
- Development ROM: `8e2c1dd948ae4b97f51aaa00437f9568af16ee8722f03f38b894953d4e1360b8`
- Input 128 KiB fixture: `615c625ab4b04348156a525a30fc0cead7817d586ac1370eadc78ec47962f8e4`
- Nezad checkpoint: `013e27615edf17736f9201f456039178b6996f04749381f96d0672def155ed7b`

ROMs, batteries and save states are not included. No new public preview or full patch was released.

**Next milestone step:** Check Ally’s HP, pursue the Dwarf out of Nezad, and verify that the native battle opens the desert passage.
