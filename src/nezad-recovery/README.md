# Recovered campaign: Nezad and the Elder

The recovered campaign crosses the remaining volcanic cavern rooms,
reaches Nezad, hears the Elder recount the food theft and triggers the
Dwarf sighting. The Dwarf flees. The native save cold-reopens beside
the woman at the eastern house. Ally has 100 coins and the learned
Flood move was available on the recovered campaign. These checks do
not include defeating the story Dwarf.

## Localization and verification

- Restored the **Nezad Village** arrival and removed its duplicate
  Japanese line. Replaced the Elder's Japanese nameplate without
  changing his dialogue body. A matched replay of the investigation
  from the genuine Elder dialogue checkpoint produced **identical**
  64 KiB saves before and after the localization.
- Restored the terrain duplicate-caption cleanup carried by the
  earlier Nezad code. The pictured Geyser test changed only its
  Japanese overlay pixels. The Desert overlay removal is checked
  by byte guards here; a fresh Desert battle capture on this
  recovered branch is still pending.
- A separate natural Harpy encounter exposed the Japanese Wind
  follow-up ticker. Both Wind variants are now English. The pictured
  variant was observed at native 240×160, with the original damage
  and turn rules unchanged by the text patch. The second wording
  variant passed code checks, not a separate live encounter test.
  The stock Japanese Counter notice seen in that battle is a separate
  open text item. This is not the late Twin Peaks Harpy fight.

![Nezad and battle-text screenshots](../../preview/nezad-recovery-preview.png)

## Rebuild and replay

1. Build the [recovered Volcanic Path ROM](../volcano-recovery/README.md).
2. Run `python rebuild_nezad_route.py VOLCANO.gba NEZAD.gba`.
   Output SHA-256:
   `68039c05c993827a492fe9f49b7fd96fe70d7a348de1d059b7c85cc8a939e4d2`.
3. Run `python localize_wind_ticker.py NEZAD.gba FINAL.gba` with
   Pillow and Liberation Sans Bold Italic. Output SHA-256:
   `9d55110f57ad0bfe72f039b5fcbb2a5616cce6a11ad5620d249a21f6ea3945fd`.
4. The [inner-cavern tape](inner-cavern-replay.txt) runs on **NEZAD.gba**
   from the previous Volcanic Path battery and produces the recovered
   inner-cavern continue point. Its fixture SHA-256:
   `40241a854e88c5e5dcde80c2e773d938ec9be8fd21633e1e59c10ef7fa1b0f2d`.
   Use [the native route tape](nezad-recovery-replay.txt) with that
   64 KiB save and the [interactive mGBA driver](../agadia-rescue-checkpoint/interactive.py),
   then [cold Continue](nezad-cold.txt) with the resulting native save.
   Match the [fixed clock](../seaside-recovery/README.md) at
   `1797111200` UTC. Replace each battery placeholder with your own
   exact disposable fixture. No emulator state is loaded by the
   campaign controller tapes. The full route passed on both NEZAD.gba
   and FINAL.gba. Save bytes differed; the final export cold-reopened
   at the same spot. Final save SHA-256:
   `6be335c4f21e00798ca678a2edb78e20c061522dcd392a48ef0f2aa174370124`.

The live depleted-move trigger, the 128 KiB virtual-Doll storage check,
and Twin Peaks remain open on the recovery branch. ROMs, batteries,
and emulator states are not in Git. Public patch artifacts are unchanged.

**Next milestone step:** Pursue the Dwarf, verify the victory reward,
and save at Desert Path.
