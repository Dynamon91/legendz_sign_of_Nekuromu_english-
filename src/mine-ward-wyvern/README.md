# Recovered campaign: Ward Stone and the Wyvern approach

Two controller-only branches start from the native Dwarf's Mine entrance
save. Neither requires the Soul Doll Adapter. These are route checks
from the entrance battery, separate from the Blow and Mystic Vial
checkpoints.

- **Ward Stone:** Climb around the upper corridor, descend the right
  rope, and approach the chest on the lower shelf. It awards one Ward
  Stone. The English caption matches Items; the Ward Stone remains
  after a full mGBA 0.10.5 restart. The full baseline and final route
  produced identical native save bytes.
- **Wyvern route:** Descend the second rope in the earlier rope room,
  use the lower doorway, and cross the planks to the tan cavern.
  Climb its three ropes, flee Wyrm, and take the upper exit to Wyvern.
  The native arena save cold-continues at Wyvern. A separate cold
  replay speaks to him, reads the English conversation, and triggers
  the level-12 fight. Do not treat this as a verified boss win.
- **Battle text:** Restored ten elemental follow-up captions (two
  each for Fire, Water, Earth, Light and Dark); the earlier Wind
  captions are unchanged. Wyvern's **Fire follow-up!** was visually
  checked in live combat at 240×160. At the matched sample, changed
  pixels are within the top 16-pixel text band. The other restored
  captions passed stock-row, glyph and width guards but were not
  independently triggered. No combat effects or parsing rules changed.

![In-game Ward Stone and Wyvern screenshots](../../preview/mine-ward-wyvern-preview.png)

## Rebuild and replay

1. Rebuild the [Blow and mine chests candidate](../mine-blow-recovery/README.md).
2. Run `python rebuild_ward_stone.py CHESTS.gba WARD.gba`; SHA-256
   `f8c30ed9a4bcd791dcf4b6904d4585c403f43490d8564227a1c27e5405d81c8d`.
3. Run `python restore_followups.py WARD.gba FINAL.gba`; SHA-256
   `6da7414f14ebf9a425143e20f1fb96e65bb86cf908a6cab2d7fc6d6ba05af50b`.
4. Use the [mGBA controller harness](../agadia-rescue-checkpoint/interactive.py)
   and the [fixed clock](../seaside-recovery/README.md) at epoch 1797111200
   UTC. Start `ward-replay.txt` and `arena-replay.txt` separately from
   the same mine-entrance battery. Each exports a native `result.sav`.
   Use the corresponding export in a new process with `ward-cold.txt`
   or `arena-cold.txt`. From the untouched arena export,
   `wyvern-fire-replay.txt` captures the conversation and the Fire ticker.

| Native export | SHA-256 |
| --- | --- |
| Ward Stone | `2b4584a139c40e409b88feda54a713ee1f94d9466196d0156e066007514c37e9` |
| Wyvern arena, before speaking | `397a2e4353a5d37c69e5fe3f449cce6d187471bf53d47e21f700703864a6e654` |

No ROM, saved game, emulator state or public patch is included.

**Next milestone step:** Build a winning Wyvern loadout and verify the
victory reward and onward route.
