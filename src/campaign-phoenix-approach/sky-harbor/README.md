# Seaside to Marinova on one 128 KiB save

The test starts from the independent SkyEmu v4 campaign's native Seaside
battery and follows the original route through the cave, Middlesouth, Leila's
audience, and the original ferry prompt. The game reached Marinova Harbor
without an adapter, altered story flags, or an emulator savestate. The game
displayed “Game saved.” An independent process loaded that same 131,072-byte
file, cold-continued at the harbor, and read the virtual Doll at 288 XP with
no active Auto-Quest. The upper 64 KiB matches the exact input from Seaside;
the new lower bank records the campaign progress. The test did not require a
manual bank merge or an emulator save-type override.

Replay with stock SkyEmu v4 engine commit
`36771a16bfde7eb5c1c0315877b5e465e6f38858`, pinned UTC epoch
`1797113400`, and the same campaign ROM as the last training checkpoint
(SHA-256 `c011e107d973dc681ccf46cb3d48868e32240468f5d06a2105a821bbb164db85`).
Use `seaside-to-harbor.sky` with the native Seaside Goblin fixture and
`harbor-continue.sky` in a fresh process with the resulting `legendz.sav`.
Output SHA-256 `611530470ef3cd69fa32fef06810c1cc07aee9c6a3a8f9ef97133dcf9d6f97da`.
The replay contains controller actions, screenshot commands, and one normal
disk export after the game's save. The game, batteries, and emulator states
are not in this repository.

[Native 240×160 screenshots](../../preview/marinova-sky.png)

Desktop save behavior in this engine does not verify the phone app, remedy
stock mGBA's RTC read, or verify the whole campaign. The legacy Fire Trial
anchor is separate and unchanged. Four of ten project milestones verified.

**Next milestone step:** Advance the same expanded-save run through Mia's
assignment and Rockwall while continuing the separate Fire Trial fight.
