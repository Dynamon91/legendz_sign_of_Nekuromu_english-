# Desert Path cavern checkpoint

This checkpoint starts from the native Desert Path entrance battery. On desktop mGBA 0.10.5, continue without the adapter, win the Lizard encounter, flee the Salamander, and open the ledge chest. The chest awards exactly one **Element Orb**. Save through the native menu and restart to continue by the open chest, with the Orb retained. This checkpoint does not verify the way out of the cavern or the Dwarf's Mine fight.

A separate replay from the same untouched input battery reaches the Humbaba encounter and loses. The native defeat ticker now reads **You lost…**, and the game still returns to Nezad. The loss is a test of the defeat screen, not part of the Orb checkpoint.

## Changes

- The Element Orb pickup now uses its established English inventory name. A display-only lookup selects item 12 only for the native field pickup script family. It preserves stock item properties and delegates all other calls to the previous lookup.
- The defeat ticker uses the existing English battle font in the original slot, preserving its terminator and text length in glyph codes.

## Verification

The continuous chest route worked on the input and final builds. Inventory and the cold Continue frame matched pixel for pixel; the two native chest batteries are byte-identical. The defeat replays displayed the same battle scene and returned to the same Nezad screen; the matched English and Japanese battle frames change only the top ticker. No save flags or game values were injected.

1. Reconstruct the [Desert Path development ROM](../desert-path-checkpoint/README.md).
2. Run `python localize_desert_cavern.py DESERT.gba CAVERN.gba`.
3. Replay each ROM with `python replay_cavern.py ../agadia-rescue-checkpoint/interactive.py ROM DESERT_BATTERY RTC_SHIM OUT`, using the same desktop mGBA core and fixed clock as previous checkpoints. Run each replay again with `--loss` in the same output folders.
4. Verify with `python verify_cavern_frames.py CONTROL LOCALIZED`.

- Input ROM SHA-256: `32c4f387d113f683da61a7a2189a4478a9703b60bfe34f6df07741cee4375394`
- Localized ROM SHA-256: `fb23c3d06b4c9d3931df1237966c52612a540af0aad34e476ad1f444601c191d`
- Initial 128 KiB fixture SHA-256: `51d91321b93fb454fb554e5d4a9b24367a7b6a932a6c5a6e8bfb2b859d82e221`
- Orb checkpoint SHA-256: `b363d89822d127f8651c61ee1503c7b4c495b4f13e5c0641e4f4c63b569c538c`

[In-game screenshot comparisons](../../preview/desert-cavern-checkpoint.png). ROMs, batteries and save states are not included. No new public preview or full patch was released.

**Next milestone step:** Find and verify the exit from Desert Path, then reach the Dwarf's Mine boss.
