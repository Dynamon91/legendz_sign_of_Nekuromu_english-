# Ancient City arrival

![Desert entrance, corrected banner, retained Magic Stone, and the fire scene](../../preview/ancient-city-arrival.png)

- From the native post-Wyvern battery, a continuous controller replay left Dwarf’s Mine, returned to Kalahari East, and entered the stone monument that leads to Ancient City. Random encounters were fled using the ordinary battle menu. No teleport, state injection, or campaign edits were used.
- The arrival banner now reads **Ancient City**, the same name as the existing map and field menu. The duplicate Japanese subtitle was removed. Original arrival timing, room layout, and story scripts remain unchanged. Paired entry tests from the same normally reached outdoor frame differed only in the two banner regions. The native save output was byte-identical.
- Native Save and a clean mGBA restart reopened Ancient City without the adapter, with Magic Stone still at quantity one.
- Separately, moving past the white stairs in the city started the native fire scene, English dialogue, and level-12 Wisp battle. The first attempt ended in defeat and a normal return to the desert pool. The separate pre-fight battery is intact; the fight and city have not been cleared. The food handoff in Nezad remains open. No new public patch was released.

## Reproduce

1. Build the [Wyvern victory ROM](../wyvern-victory-checkpoint/README.md), SHA-256 `3e569240229f3c8b1ba722179398c7e5b72e0a44d6d23b284d182dc7a9ff08df`. Apply `python localize_ancient_city_banner.py BEFORE.gba AFTER.gba`; output SHA-256 `b48dd3f006d205f47d1f60e8410625a82bf0269773d5ab649c61ccf52607f79e`.
2. Run `mine-to-ancient-city.txt` from the cleared Wyvern battery using the [mGBA controller runner](../agadia-rescue-checkpoint/interactive.py) at fixed epoch 1797113780, TZ=UTC. Substitute the absolute private battery path for `@BATTERY@`. The recorded directions and encounter timings apply to the pinned initial battery, clock and build. The resulting 64 KiB campaign output SHA-256 is `e3cd4bd4b57fb96271f15e2287a875819740b8de3bdaac17ac2cb528e8fc1eed`.
3. The matched `compare-banner.txt` branch starts from the normally reached monument approach before taking the final step in. The snapshot can be obtained by recording `day2.state` before the `run 75 4` that follows `shot day2.png` in the continuous route. The control and edited saves are equal to the full replay save.
4. For this private fixture only, append the unchanged upper bank from the exact cleared Wyvern input before using `cold-ancient-city.txt` in a fresh process. This is not a general save repair. No ROMs, batteries or emulator states are in the repository.
