# Dwarf’s Mine chest localization

The two chest pickups now use the same English names as the existing inventory: **Aroma Dew** (item 9) and **Ward Stone** (item 39). The patch affects only their pickup display rows; the item records, loot amounts, inventory, terrain and story progression are unchanged. The Mystic Vial hook remains in the lookup chain.

![Matched controller replays of the two chests and both inventories after restart](../../preview/dwarf-mine-chest-localization.png)

## Verified on desktop mGBA, without an adapter

- Aroma Dew: cold Continue from the native Mystic Vial checkpoint, walk back along the middle tier to the west chest, open it and save in-game. A new process cold-continued next to the opened chest and showed one Aroma Dew.
- Ward Stone: the native lower-rope branch in the earlier room leads to this chest. The seed was saved there before opening it. Both ROM variants cold-continued the same seed, opened the chest using the controller, and saved in-game. It still showed one Ward Stone after another cold Continue.
- For each item, baseline and edited battery outputs were byte-identical. The matched pre-pickup, inventory and cold field frames were pixel-identical. The caption comparison ignores the phase of the animated continue arrow; the remaining difference is confined to the item-name line. Both captions fit at GBA resolution.
- These are separate controller replays from native batteries, not one uninterrupted playthrough. The visible doorway below the Aroma Dew ledge and the mine boss remain unverified. No story flags were altered to skip them.

## Rebuilding and replaying

Use the verified Mystic Vial build (SHA-256 `b8e504f37e588c24287ea5c09102fd74b1b4b439328946d7dc10ccb15874ccce`) as the input to `python localize_mine_chests.py baseline.gba localized.gba`. Expected output SHA-256: `6a2c2c402543ac7c9665b699f5cd0d644c2ac850c14e9770fb99d4f1a5d87666`. This is a development step, not a release or a patch for the public demo.

The text tapes use [the existing libretro controller runner](../agadia-rescue-checkpoint/interactive.py). Substitute an absolute native battery path for `@BATTERY@` before piping into the runner. `aroma-pickup.txt` starts with the Mystic Vial checkpoint. `ward-seed-route.txt` starts from the Desert Path Element Orb battery on the [Desert Cavern build](../desert-cavern-checkpoint/README.md) (SHA-256 `fb23c3d06b4c9d3931df1237966c52612a540af0aad34e476ad1f444601c191d`); the exact timing of this earlier route is build-dependent. `ward-pickup.txt` starts from the resulting native pre-chest checkpoint. `reload-route.txt` starts a fresh process with a post-pickup battery.

The tests used the fixed clock at epoch 1797111200 with TZ=UTC. In these fixture replays the core emitted a 64 KiB campaign bank; the 128 KiB restart fixtures append the untouched upper bank from the exact input battery. This is not a general save migration procedure. For the frame verifier, put outputs under `aroma7`, `aroma8`, `ward7` and `ward8` (7 baseline, 8 changed); place the checked restart battery under `cold.sav` in each folder, then run `python verify_mine_chest_frames.py` from their parent directory. No ROMs, batteries or emulator states are in the repository.
