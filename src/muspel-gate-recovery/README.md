# Recovered campaign: Wind Pendant and Muspel’s flame gate

The native post-Gorgon save returned from Gray Cave’s lower alcove, crossed
the outer plateau, descended the cave rope, and crossed the desert stream
at its eastern bend. The path continued into Ancient City without the
Soul Doll Adapter. Random encounters were fled through the normal menu.

Two separate native cases verify the story gate:

- The post-Wisp save **without** the Wind Pendant reached the flames,
  was blocked, and returned to the stairs.
- The post-Gorgon save **with** the Pendant extinguished the flames in
  the native scene and crossed into Muspel’s room. A native save and a
  fresh mGBA process reopened beyond the gate with the Pendant still in
  Key Items.

Localized **Muspel** in the field nameplate. The checked dialogue frames
differ only inside (72,103)–(117,113) inclusive; the native Greedo intro
and the following summon frame are pixel-identical. The matched positive
campaign exports before and after the edit are byte-identical.
Greedo’s encounter starts normally; neither boss victory is claimed.

![Native gate and nameplate captures](../../preview/muspel-gate-recovery.png)

## Rebuild and replay

Use the [Gorgon victory recovery ROM](../gorgon-victory-recovery/README.md),
SHA-256 `377d278549d4f83c9600e3ccf68bae296a7a3ef65eb4b85f4c653033a6b7eb25`.
Run `python localize_muspel_name.py BASE.gba FINAL.gba`: output SHA-256
`1305a94c5cdb5c1996da0604b09afc2f67c292ee077266ded4f9adfae1e426bc`.
Use the desktop [mGBA controller runner](../agadia-rescue-checkpoint/interactive.py),
fixed UTC epoch `1797111200`. Use a fresh process for each tape; replace its
marker with the native input battery path.

| Input | SHA-256 | Tape |
| --- | --- | --- |
| Post-Gorgon | `c8d0891815a3f46b6d6d08d025b50cc63ef9ba83afbfe9c3ce469bd136016218` | `pendant-to-plateau.txt` |
| Gray Cave return plateau | `527826d415232f1b39169fdb6ba0bd5a5cdcc2aa4d968275f1f775972c69a4f3` | `plateau-to-muspel.txt` |
| Muspel’s room | `56df5715908561ccba3ec864ee41c5e27a086cdfd796598f0b00918e5614d7a4` | `muspel-opening.txt` (includes cold Continue and Key Items) |
| Post-Wisp, without Pendant | `278c44bde25b567fdd050a631dcd0c8c331a3e4089d17c8719e109432c3180f2` | `no-pendant-control.txt` |

Both compact positive route tapes were rerun on BASE and FINAL and
produced the exact expected native 64 KiB exports. The tapes use only
normal controls and native save files, no imported emulator states.
No ROM, saved game, emulator state, or public patch is included.

**Next milestone step:** Defeat Greedo and Muspel, then verify the
battle reward and the next Nezad story handoff.
