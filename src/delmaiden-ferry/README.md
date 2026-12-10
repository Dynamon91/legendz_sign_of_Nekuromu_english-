# Delmaiden’s ferry to Marinova

From the native post-Phoenix save, a single controller-only mGBA replay walked back through Dragon’s Den, the Undersea Path, Galeria, Golem’s Forest and Rooth Area. No physical Soul Doll Adapter, debugger flag changes or emulator save states were used in the proof tape.

- Delmaiden Harbor: Dino offered passage. No kept the party at the pier and left the option available. Yes started the crossing and reached Marinova Harbor.
- The ferry was available with Raji’s shaved-ice kit quest still incomplete.
- Dino directed the party to the temple. The replay walked into Marinova’s market, used native Save, and cold-continued at (144, 280), Ally level 24, 138 HP and 100 coins. The follow-up temple scene and the Island Cave gate are still open.
- No game data or localization changed on this checkpoint. The English ferry dialogue was readable at native 240×160.

[Native screen captures](../../preview/delmaiden-ferry.png)

## Reproduce

Use the [mGBA runner](../agadia-rescue-checkpoint/interactive.py), the same fixed RTC epoch 1797131000 UTC, and the Volcano counter-caption build, SHA-256 `95bc18f283ed37d87071495d5c90745f97a2d5e501ec3cc60a15cfca6235ebaa`. In `return-to-marinova.txt`, substitute the absolute private post-Phoenix native battery path for `@BATTERY@`. The runner emits 64 KiB; pair it with the unchanged upper 64 KiB from that exact input battery for `marinova-continue.txt`. This is not a test of automatic upper-bank persistence. No ROM, battery or emulator state is included.
