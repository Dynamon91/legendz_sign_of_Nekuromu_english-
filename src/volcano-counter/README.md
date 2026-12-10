# Volcano’s Trial of Fire

The normal upper lava route leads to Volcano’s chamber. Walk east around the lava on the upper ledge, then use the passage on the northeast wall. The adapter-free replay entered the chamber, completed Volcano’s dialogue, and defeated Phoenix with native battle inputs. Volcano awarded the Fire Command Emblem and introduced V Drive. Dino then directed the party to the boat in Delmaiden. The actual ferry crossing is still open.

A native save taken before the introduction cold-continued at (192, 240) in the arena. After the victory replay, a second native save cold-continued at (224, 208), with Ally at level 24. Approaching Volcano now produces his cleared-trial dialogue instead of restarting combat. The emblem award itself was observed in the native scene, not as a separate Key Items inventory entry.

The fight exposed a Japanese retaliation caption. The fix reuses the already-localized `Counter!` artwork and changes only the corresponding text pointer. At the matched native 240×160 frame, the pixel difference is limited to the top ticker at (15, 3)–(78, 16). No damage, battle rules, monster stats or story flags are changed.

[Native captures](../../preview/volcano-victory.png)

## Reproduce

Run `python localize_counter.py BASE.gba OUT.gba` with the exact Dragon’s Den chests build, SHA-256 `d44c6cfa2677bd2e97771a0fcfa3b334bbb2da5d50a1042b870371b2473446d4`. Output SHA-256: `95bc18f283ed37d87071495d5c90745f97a2d5e501ec3cc60a15cfca6235ebaa`.

Use the [mGBA runner](../agadia-rescue-checkpoint/interactive.py) with RTC epoch 1797131000 UTC. Start the arena checkpoint and winning trial replays from the private Den entrance battery. Start each cold replay from its resulting native battery. Substitute the absolute paths for `@BATTERY@`. Both route tapes use only native controller inputs. Each 64 KiB emulator export was paired with the unchanged upper bank of the exact input battery for cold Continue; this does not verify general upper-bank persistence. No ROMs, batteries, or emulator state snapshots are in the repository.
