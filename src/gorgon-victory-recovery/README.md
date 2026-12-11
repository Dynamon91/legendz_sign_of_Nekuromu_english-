# Recovered campaign: Gorgon defeated

Level-8 Ally defeated the level-15 Gorgon using Flood on the current
Gray Cave candidate. This is a continuous native controller replay from
the full-HP pre-fight battery. There is no Soul Doll Adapter, emulator
state, altered inventory, or stat override in the replay. The recorded
ordinary button timing matters because battle outcomes vary with timing.

The battle awarded one **Fire Crystal**. The post-battle scene awarded the
**Wind Pendant**. Native Save and a clean mGBA process reopened the cleared
alcove with the Wind Pendant in Key Items and two Fire Crystals (one held
before the fight). The [separate negative control](../gray-cave-alcove-recovery/README.md)
verified the fire gate refuses entry without the Pendant. The positive
crossing still needs a recovered-route replay.

![Gorgon victory, Wind Pendant, and cold inventory](../../preview/gorgon-victory-recovery.png)

## Reproduce

Use the [Gray Cave alcove recovery build](../gray-cave-alcove-recovery/README.md),
SHA-256 `377d278549d4f83c9600e3ccf68bae296a7a3ef65eb4b85f4c653033a6b7eb25`.
Use the desktop [mGBA controller harness](../agadia-rescue-checkpoint/interactive.py),
fixed UTC epoch `1797111200`. Run `gorgon-victory.txt` from the exact
pre-fight native battery `c39b9e90e0112092d1d1a10d5a5da83f7e6f8ca6c0b9798cc616e4e882ed41bd`,
substituting its path for `@GORGON_BATTERY@`. The output is a native 64 KiB
battery (SHA-256 `c8d0891815a3f46b6d6d08d025b50cc63ef9ba83afbfe9c3ce469bd136016218`).
Use that exact export for `pendant-cold.txt` in a fresh process.

The localized battle/chest changes are in the parent checkpoint. No ROM,
saved game, emulator state or public patch is included.

**Next milestone step:** Return to Ancient City and verify that the
Wind Pendant opens Muspel’s flame gate.
