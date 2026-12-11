# Recovered campaign: Gray Cave alcove and Gorgon

The initial cave export cold-continues at the entrance. The nearby chest
awards one **Stone Cure** and it remains in Items after a full restart.
The native cave rope then leads onto the upper shelf and across to the
ledge above Gorgon. A native Save and cold Continue reopen that overlook.

From the overlook, go right past the alcove, then down around the
outer platform, left along the lower edge, and back up the inner path.
This reaches Gorgon from below. The controller route flees the random
Troll to preserve full HP, saves at Gorgon, and starts the level-15
encounter from cold Continue without the Soul Doll Adapter. A separate
run won the Troll battle with Flood and retained its **Stone Cure** drop
after restart. In another cold replay, the post-Wisp save without the
Wind Pendant could not pass Muspel’s flames and was returned to the stairs.

## English changes and checks

- The field chest notice now says **Stone Cure!**. Matched captures differ
  only in (72,140)–(227,158) inclusive. The inventory frame and native
  save match exactly before and after the edit.
- The Limestone Cave battle header keeps its original English art; only
  the duplicate Japanese text is removed. Matched native Troll intro
  frames differ only in (0,24)–(55,44) inclusive.
- Gorgon’s introduction is already in English on this candidate. This
  checkpoint does not verify a Gorgon victory, the Wind Pendant reward,
  or a positive flame-gate crossing. The top-level milestone remains open.

![Native Gray Cave captures](../../preview/gray-cave-alcove-recovery.png)

## Rebuild and replay

Start with the exact [Wisp/Gray Cave recovery ROM](../wisp-gray-cave-recovery/README.md),
SHA-256 `48126203b8097d40b78bd43395435c50864cadcb0dc28041e8f96f8a685a2f0f`.
Apply `localize_gray_chest.py BASE.gba STONE.gba`, then
`clean_limestone.py STONE.gba FINAL.gba`. These produce
`2e85bb621027e78be04b33bd75b58c89a171e4a3e75b925c7881d301873cd8ec`
and `377d278549d4f83c9600e3ccf68bae296a7a3ef65eb4b85f4c653033a6b7eb25`.
Use the desktop [mGBA controller harness](../agadia-rescue-checkpoint/interactive.py),
fixed UTC epoch `1797111200`. Use a fresh process for every tape. Replace
the marked native input path on the first line of each tape:

| Native battery | SHA-256 | Tape(s) |
| --- | --- | --- |
| Gray Cave entrance | `bf71075052df9a0100341764d77719589f1cfb7423f9ad597794389c32ab0036` | `stone-cure.txt`, `limestone-battle.txt`, `alcove-route.txt` |
| Stone Cure chest export | `efd001eae3f38622f619fb39359c2c0ac33a99363d5a39e8dbcc784e8db6f087` | `stone-cure-cold.txt` |
| Upper alcove export | `5273752ee5eab83bc497be64bf72507d5eb20b47404fffb6870471f1424a0cdf` | `alcove-cold.txt`, `troll-victory.txt`, `gorgon-approach.txt` |
| Post-Troll export | `d125b8617d3a1f4ad9d7ed821cecca1b9f01022bc072380768fd4770e6b1c6d3` | `troll-cold.txt` |
| Full-HP Gorgon approach export | `c39b9e90e0112092d1d1a10d5a5da83f7e6f8ca6c0b9798cc616e4e882ed41bd` | `gorgon-opening.txt` |
| Post-Wisp export | `278c44bde25b567fdd050a631dcd0c8c331a3e4089d17c8719e109432c3180f2` | `flame-gate-blocked.txt` |

No ROM, saved game, emulator state or public patch is included.

**Next milestone step:** Win the Gorgon fight, verify the Wind Pendant
survives a restart, and test the positive flame-gate crossing.
