# Recovered campaign: Wyvern defeated

Starting from the native pre-fight arena battery, level-7 Ally defeated
level-12 Wyvern using Claw, the Earth Core (Earth Shift), and the healing
items already in the bag. The replay uses ordinary controller input
throughout. No Soul Doll Adapter, Auto-Quest training, or modified game
values were used. The recorded finish includes a missed Wyvern attack
just before the winning Claw, so the exact battle timing matters.

The victory awarded **44 XP and one Fire Crystal**. The Dwarf agreed to
return the stolen food. The cleared arena save cold-continued with the
Fire Crystal still in Items. A separate battery-only replay left the
cleared arena through the tan cavern; Ancient City was not reverified
here.

## Text and regression checks

- Restored the **Fire Crystal** Found caption. The caption-only
  candidate and its control made identical native victory saves.
- Restored the seven Shift Element captions, and observed **Earth
  shift!** during normal combat. The other six passed code checks.
- Translated the native defeat ticker to **You lost...**. The separate
  deliberate loss showed the English ticker and returned to the same
  Kalahari East frame as the control.
- On this recovered 64 KiB arena fixture, Surf Tor still rejected the
  Doll at its ownership check; the exported save was unchanged.
  This note does not diagnose all saves or claim Auto-Quest is fixed.

![Native Wyvern victory and reward screenshots](../../preview/wyvern-victory-recovery-preview.png)

## Rebuild and replay

Rebuild the [Ward Stone/Wyvern approach candidate](../mine-ward-wyvern/README.md),
then apply, in order:

1. `python restore_defeat.py APPROACH.gba DEFEAT.gba`: SHA-256
   `b938a5a1ff50973228603e7e8b777826e5fca2af1ebe7aecb8cc42437499ee08`.
2. `python restore_shift.py DEFEAT.gba SHIFT.gba`: SHA-256
   `417482c0e39595762b6e5355672da914f5616cf85afaf6516167e01b5cdbe1ea`.
3. `python rebuild_fire_crystal.py SHIFT.gba FINAL.gba`: SHA-256
   `f0dc19d40cfe2131dc41605a550383ffdcb04c06a2920f82d34492075a3dd0b6`.

Use the [mGBA controller harness](../agadia-rescue-checkpoint/interactive.py)
at fixed UTC epoch 1797111200. Put the native arena battery path on the
first line of `wyvern-victory-replay.txt`, `defeat-replay.txt` or
`earth-shift-replay.txt`. The latter two are independent test runs.
The Surf Tor rejection tape uses epoch 1797111860.

The victory battery SHA-256 is
`27139f1fadb94db4d198bbc34b9833895439f645eb93d68077cc40a48857c836`.
Start fresh processes with this export and `victory-cold.txt` or
`victory-exit.txt`.

No ROM, saved game, emulator state or public patch is included.

**Next milestone step:** Leave the mine, enter Ancient City, and verify
its arrival banner and the fire scene.
