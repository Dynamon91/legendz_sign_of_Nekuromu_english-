# Dragon’s Den chest captions

Two native Dragon’s Den chests used Japanese item names. The field-pickup display now matches the English inventory: HP Essence (49) and Fire Crystal (29). The existing rendering hook’s fall-through chain is preserved. No item records, loot amounts, battle logic, or story flags are changed.

[Native 240×160 captures](../../preview/dragons-den-chests.png)

From the same Den entrance campaign battery, two separate mGBA controller replays open the chests and use native Save with no physical adapter. Parent/modified 64 KiB exports match for both replays. After cold Continue the inventory shows one HP Essence on its replay, and four Fire Crystals (up from three) on the other. The second route reached the lower lava passage. The Den boss, its story reward, and the next campaign gate have not been verified.

## Reproduce

Run `python localize_den.py BASE.gba OUT.gba` with the exact Undersea/Dragon’s Den development ROM (SHA-256 `2449c1a1fe4eb46a80b5b854d660149fab13a696d01c10595bfe92c73a6e35e8`). Output SHA-256: `d44c6cfa2677bd2e97771a0fcfa3b334bbb2da5d50a1042b870371b2473446d4`.

Use the [mGBA runner](../agadia-rescue-checkpoint/interactive.py) with fixed RTC epoch 1797131000 UTC. Substitute the absolute private Den entrance battery path for `@BATTERY@` in the two pickup tapes. In each inventory tape, use the corresponding native post-pickup battery. This harness exported 65,536 bytes; for each cold test the exact unchanged upper bank of the input battery was appended. No ROMs, batteries, or emulator state snapshots are included, and this is not an upper-bank persistence test.
