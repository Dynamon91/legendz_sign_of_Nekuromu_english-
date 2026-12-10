# Ancient City boss victories: Greedo and Muspel

- The same native campaign continued from the room beyond the fire gate. Ally earned level 23 through the built-in Surf Tor Auto-Quest and fought both bosses in one continuous mGBA controller replay without the adapter. Used Claw and the game’s own elemental shift. No inventory, stats, or story flags were injected.
- Muspel dropped one Flame Card in the localized replay. The post-battle story sends the player to Nezad Village. Native Save and a fresh mGBA process reopened the cleared room and showed the Flame Card in Items.
- Localized all six “power” battle messages. Fire was seen on the ordinary Greedo route. The other five were checked for line fit with display-only probes that selected each string in the Fire renderer; those probes are not evidence for the other elements’ native trigger conditions. Before/after display captures differed only in the ticker. Cue text length can shift the timing of a fixed input tape, so identical loot rolls are not assumed across the cue update.
- Localized the Flame Card label in the native battle Found ticker only. Matched runs on the cue-only and cue-plus-card builds gave byte-identical saved campaign banks. The native reward was not changed by the name fix.

![Desktop mGBA evidence](../../preview/muspel-victory-checkpoint.png)

## Reproduction
1. Build on [the Muspel nameplate development ROM](../muspel-fire-gate/README.md), SHA-256 `4501f0963c8db2c623676c80f4182a46f99574656c9fbe1f242b59eeded15d6c`. Apply `python localize_element_power.py BEFORE.gba CUES.gba` (SHA-256 `5dab15273fc34d29c5015872450cb0b7b9279aa250574b584db1e67801cb5922`), then `python localize_flame_card.py CUES.gba FINAL.gba` (SHA-256 `103e11662d6e508078f14e1e9c9590cb1349436622d9af22af21719bbf420e74`).
2. Starting with the fire-gate battery documented at that checkpoint, use the [Surf Tor departure and return tapes](../wyvern-victory-checkpoint/README.md) with the fixed UTC clock. Eight rounds on BEFORE produce the level-23 fixture. For round i (zero-based), depart at epoch `1797120000 + 1100*i` and return 900 seconds later; use each round’s native return battery as the next input. The trained battery SHA-256 is `eecb6671497f6812db02f00d663ed84e351a2c7b69c385d47a4fcae61d41a515`.
3. Replay `muspel-victory.replay` on CUES and FINAL at epoch `1797131000`. Use the [mGBA controller runner](../agadia-rescue-checkpoint/interactive.py); substitute the appropriate private file for `@BATTERY@`. Both 64 KiB exports have SHA-256 `848abf6d1c14e7a2598c3c23eedf2bca65d4c538683b6ea64a11c71e34025a42`.
4. For this fixture only, append the unchanged upper bank of the exact trained battery to the campaign export before `cold-continue.replay`. Combined fixture SHA-256: `c0783a57f99e40ea9a6e1f15f273631166b43447dc6471d5dc7531b3812d01a5`. This is a campaign and inventory cold check, not validation of frontend Doll storage. No ROMs, battery files, or snapshots are included.

**Next step:** Return to Nezad and verify the temple handoff and eastbound gate. The public preview is unchanged.
