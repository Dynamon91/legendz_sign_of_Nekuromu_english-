# Recovered campaign: Mia and Rockwall Cave

The recovered Marinova Harbor save cold-loads in mGBA 0.10.5, reaches
Mia's audience, receives the request for the Proof of the Saga, and
reopens in Rockwall Cave without the Soul Doll Adapter. These route tests
use ordinary controller input and native saves, not injected story flags.

## Changes and checks

- Reapplied the earlier nameplate and arrival fixes to the recovery
  branch. Mia's English nameplate uses the existing dialogue font.
  “Rock Cave” is now “Rockwall Cave,” matching the assignment, without
  the duplicate Japanese subtitle. The paired audience frames only
  changed in the nameplate. Full-route save exports are **not**
  byte-identical; they differ by six bytes.
- From the native Rockwall entrance battery, a second controller-only
  replay won the natural Undine fight near the lower chest and opened
  the chest. The old reward line showed the wrong glyphs. Both versions
  correctly awarded the item, but the updated field box now reads
  **Spirit Dew**. The earlier chest-only formatter fix does not write
  battle text or change the reward. The matched runs wrote byte-identical
  64 KiB saves, SHA-256
  `5692c6c8f92027a1cacd992177c52c497e6982aef2bc040fd2d294af7bc32d2a`.
  A full restart reopened the updated save with **Spirit Dew ×3**.
- The Centaur/Proof reward and actual “No move” trigger still need
  gameplay verification on this recovered chain. Public release
  artifacts are unchanged.

![Native screenshots](../../preview/rockwall-recovery-preview.png)

## Rebuild and replay

From this checkout, using Python 3.11+ with Pillow and Liberation Sans
Bold Italic:

```sh
python src/rockwall-recovery/build_recovery.py CLEAN.gba \
  patches/Legendz-New-Game-Warning-English-Preview.zip PRIVATE-TEST.gba
```

The helper checks the original and every intermediate SHA-256, builds in
a temporary directory and refuses to overwrite an existing output.
Expected output:
`f6d03d579ea036e412a0e840c0944b5e01d3e5870272ad13da0e31d71a4d4548`.

Use the [temple replay](../marinova-temple-rockwall/replay_temple.py), the
[telemetry driver](../first-auto-quest-from-reborn/telemetry.py), the
[fixed clock](../seaside-recovery/README.md) at `1797111200` UTC, and the
[native Harbor fixture](../marinova-recovery/README.md). The Rockwall
entrance battery used here has SHA-256
`9a38aa8e9ca8b6534f5894afec44c46dfad9789473ff64bc0f1017f89edd60ff`.
Feed [chest-replay.txt](chest-replay.txt) and then
[chest-cold.txt](chest-cold.txt) to the
[interactive mGBA driver](../agadia-rescue-checkpoint/interactive.py),
substituting the matching disposable batteries for the placeholders.
Do not commit ROMs, batteries, or emulator state files.

**Next milestone step:** Reach Centaur, verify the Proof of the Saga
reward, and test that Mia's hand-in opens the way to Agadia.
