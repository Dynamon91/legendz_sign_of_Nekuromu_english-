# Ancient City and the fire scene

[████░░░░░░] **4/10 project milestones verified.** No release patch.

- ✅ After Wyvern's defeat, left Dwarf's Mine through the rope rooms, crossed Kalahari East, and entered Ancient City from the stone monument.
- ✅ Triggered the original fire scene, defeated the level-12 Wisp with Claw and one Spirit Dew, and received the **Fire Crystal**. The cutscene then cleared the flames and gave the northwest clue toward Gray Cave.
- ✅ The same 128 KiB campaign reopened without the adapter and retained the original Soul Doll's 288 XP and inactive quest. The upper bank was byte-identical across the route. No bank merge or story edit.

![Native game captures](../../preview/ancient-city-wisp-native.png)

## Reproduction

Use the [Nezad development build](NEZAD-INVESTIGATION.md) `2a9b4a725cfbf4f695c42fe7e8db98ae76ab514ea1fbf045d53f28da0482559a`, SkyEmu v4 core `36771a16bfde7eb5c1c0315877b5e465e6f38858`, and UTC epoch `1797113400`.

- [Wyvern to Ancient City](wyvern-to-ancient-city.sky): starts from the [native Wyvern victory](WYVERN-NATIVE.md) output `93f5cdce310cd9b4699d55cd41d196d0ea00be2cfa3f4f74161ad4913384cc55`; outputs `d5d107e8782c3b32fb740047ba7a114cf6528e74424a28df1edf1914d0318c00` and cold-continues at (240,144).
- [Fire scene and Wisp victory](ancient-city-wisp.sky): starts there and exports `58856c22ac3b7c7fe6024b6afc379a51dc7cdd43bbb79b774a6ea26aa6c888db`. Native cold Continue at (88,24).
- Tapes, notes and captures only. No ROMs, batteries or emulator states are in the repository.


## Gray Cave reached

✅ Followed the northwest route from the cleared Ancient City and used the normal retreat option in the road encounters. The [Gray Cave controller tape](wisp-to-gray-cave.sky) produced one 131,072-byte native save, SHA-256 `2bf742e7088bc4302c1f73b5bf416b4ca322a917f78ef76b4fbebe407a35764f`, cold-continued at (72,128) with the same upper bank, original 288 Doll XP and no active quest. [Cold Continue capture](../../preview/gray-cave-native.png) · [In-game location](../../preview/gray-save-menu.png).

**Next milestone step:** Explore Gray Cave, defeat Gorgon, and recover the Wind Pendant.
