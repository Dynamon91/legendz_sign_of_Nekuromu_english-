# Marinova temple to Jogjaga Islands

A controller-only desktop mGBA replay started at the native Marinova market save. Mia confirmed the Fire Command Emblem, and Leila gave the Wind Dragon King lead. The route crossed the Rigor shallows, entered Island Cave, and passed the man after he said the tide was out and left the passage. It reached Jogjaga Islands and saved. The localized battery reopened at (224, 272) after a full restart without the physical adapter.

The two edits hide duplicate Japanese subtitles for Island Cave and Jogjaga Islands. The matched 240×160 frame changes were restricted to the bottom subtitle strips: (146,146)–(216,160) and (83,145)–(223,160). English banners, guard dialogue, encounters, and progression code are unchanged. Both builds completed the same controller tape; the lower-bank saves differed in six bytes, so this is not a byte-identical save claim. No other tide times or pre-temple route were tested here.

[Native screenshots](../../preview/island-cave-jogjaga.png)

## Reproduce

Run `python localize_island.py BASE.gba OUT.gba` with the exact Volcano trial development build (SHA-256 `95bc18f283ed37d87071495d5c90745f97a2d5e501ec3cc60a15cfca6235ebaa`). Output SHA-256: `36edf9cd6d8f44f2d6260c78a41a34c8f0e11dc447a558633f3a0f21ffe58dee`.

Use [the mGBA harness](../agadia-rescue-checkpoint/interactive.py) with fixed RTC epoch 1797131000 UTC. Substitute the absolute private Marinova battery path for `@BATTERY@` in `passage.txt`. The 64 KiB native output was paired with the unchanged upper bank of that exact input battery for `cold-continue.txt`; this does not verify general upper-bank persistence. No ROMs, batteries or emulator state snapshots are included.
